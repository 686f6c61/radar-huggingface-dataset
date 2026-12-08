# peter-schaefer-robotics/brickd-brick-detector

## Resumen

brickd-brick-detector es un modelo de segmentación de instancias basado en YOLO11n-seg, desarrollado por el equipo brickd (Peter Schaefer y colaboradores) para su sistema robótico de manipulación de ladrillos Duplo. El modelo actúa como detector de la cámara superior del robot, identificando y segmentando cada ladrillo y cada placa presentes en el encuadre, para que la cadena de percepción los eleve a coordenadas 3D y los rastree. Fue parte del proyecto ganador del Intel Physical AI Challenge 2026 en Zúrich.

La relevancia técnica del modelo reside en su enfoque de entrenamiento sin etiquetado manual: 1.547 fotogramas reales fueron anotados automáticamente mediante la segmentación por color de un gemelo digital, y el detector resultante se destiló a partir de ese "profesor" heurístico. El resultado es un modelo compacto (YOLO11n-seg, 640 px de entrada) que supera al profesor en F1 (0,97 frente a 0,96) y que se ejecuta en 2,1 ms por fotograma en la NPU del Intel Core Ultra X9 388H mediante OpenVINO, liberando la iGPU para la política de agarre.

El modelo está pensado para un dominio muy acotado: cinco colores de ladrillo y cuatro de placa sobre un banco de trabajo concreto. No es un detector genérico de objetos, sino un componente especializado de un pipeline de robótica físico (physical AI) cuyo código, informe y presentación están publicados abiertamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (Ultralytics), segmentación de instancias |
| Parámetros totales | no disponible (variante "n" de YOLO11-seg; el autor no publica el recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640 px) |
| Tipos de cuantización | no disponible (se distribuye `best.pt` y `best_openvino_model`) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y OpenVINO (`best_openvino_model`) |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO11n-seg, la variante nano de la familia YOLO11 de Ultralytics para segmentación de instancias. Se parte de los pesos preentrenados `yolo11n-seg.pt` y se afina durante 20 épocas con imágenes de 640 px, batch 16 y el script `train_ft.py` del repositorio. La salida son máscaras por instancia con clase asociada, que el pipeline del robot eleva a 3D en coordenadas del robot y rastrea entre fotogramas.

El dato más interesante del entrenamiento es la ausencia de etiquetas manuales. Se seleccionaron 1.547 fotogramas (uno de cada 15) de 57 episodios de grabación real y se anotaron automáticamente con la segmentación por color del gemelo digital del banco (`autolabel.py`). Las clases cubren `brick:{green,red,orange,blue,cyan}` y `plate:{green,pink,blue,yellow}`. El modelo destilado corrige parte del ruido del profesor: encuentra 158 de 162 ladrillos frente a los 152 del profesor, con F1 de 0,97 frente a 0,96, aunque con más falsos positivos (7 frente a 4). No se menciona RLHF, DPO ni aumentos de datos específicos más allá del afino estándar de Ultralytics.

## Capacidades

- Segmentación de instancias de ladrillos Duplo en cinco colores (verde, rojo, naranja, azul, cian) y placas en cuatro colores (verde, rosa, azul, amarillo).
- Detección y máscara por objeto en una sola pasada, apta para elevar a 3D y rastrear en coordenadas del robot.
- Inferencia en NPU Intel vía OpenVINO (`device="intel:npu"`), con fallback a iGPU y CPU.
- Ejecución en paralelo con la política de agarre: el detector ocupa la NPU mientras la iGPU atiende el control.
- Integración nativa con la librería Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo "thinking" ni de etiquetas think; no es un modelo generativo.

## Casos de uso

- Manipulación robótica de ladrillos: el detector alimenta la cadena de percepción del robot brickd para localizar cada ladrillo y placa en la cámara superior, elevarlos a 3D y planificar el agarre. Es su caso de uso original y el único validado.
- Automatización de líneas de ensamblaje con piezas de colores: cualquier banco de trabajo con piezas tipo Duplo de los nueve colores soportados puede reutilizar el modelo como etapa de segmentación previa a la planificación de agarre.
- Prototipado de physical AI en hardware Intel: sirve como ejemplo reproducible de despliegue en NPU con OpenVINO para equipos que quieran separar percepción (NPU) y control (iGPU) en un mismo SoC.
- Investigación en autoetiquetado y destilación heurística: el par `autolabel.py` + `train_ft.py` es una plantilla para entrenar detectores de instancias sin anotación humana cuando existe un gemelo digital con segmentación por color fiable.
- Benchmark de latencia en edge: con 2,1 ms por fotograma en NPU y 20,8 ms en CPU, es útil para medir el coste de mover percepción visual entre dispositivos de un Core Ultra.
- Docencia y demostraciones de robótica: el repositorio, el informe PDF y la presentación permiten reproducir el pipeline completo de un reto de IA física con hardware de consumo.

## Benchmarks y rendimiento

Conjunto de test verificado a mano: 33 fotogramas reales de cámara superior procedentes de 11 episodios retenidos, con 162 ladrillos y 99 placas.

| Método | Ladrillos encontrados | Falsos | F1 | Color correcto | Placas |
|---|---|---|---|---|---|
| Este modelo | 158 / 162 | 7 | 0,97 | 154 / 158 | 99 / 99, 0 falsos |
| Segmentación por color (su profesor) | 152 / 162 | 4 | 0,96 | no disponible | no disponible |
| Mejor modelo zero-shot (YOLOE-26l, prompts visuales) | no disponible | no disponible | 0,92 | no disponible | no disponible |

Latencia en Intel Core Ultra X9 388H:

| Dispositivo | ms por fotograma |
|---|---|
| NPU (OpenVINO) | 2,1 |
| iGPU (OpenVINO) | 2,1 |
| CPU (OpenVINO) | 20,8 |
| NPU con política de agarre en iGPU | 4,6 |
| Compartiendo iGPU con la política | 62 |

## Requisitos de hardware

- VRAM: no disponible de forma explícita; por el tamaño de la variante nano de YOLO11-seg y la entrada de 640 px, la huella es muy reducida y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA/AMD reciente para inferencia PyTorch; el despliegue objetivo es la NPU del Intel Core Ultra X9 388H vía OpenVINO.
- Cabe en GPU de consumo: sí, con amplio margen; también en iGPU y CPU (20,8 ms por fotograma en CPU).
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`), OpenVINO (`best_openvino_model`, con `device="intel:npu"`), exportación estándar de Ultralytics a otros backends no documentada en la model card.
- Latencia y throughput: 2,1 ms por fotograma en NPU e iGPU; 20,8 ms en CPU; 4,6 ms en NPU cuando la iGPU atiende la política de agarre. No se publica throughput en imágenes por segundo ni latencia en GPU discreta.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | F1 en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| brickd-brick-detector | YOLO11n-seg afinado | no disponible | 640 px | 0,97 | AGPL-3.0 | Hugging Face |
| Segmentación por color (profesor) | Heurística | no aplica | no aplica | 0,96 | no disponible | Código en el repo brickd |
| YOLOE-26l (prompts visuales) | Zero-shot | no disponible | no disponible | 0,92 | no disponible | no disponible |
| YOLO11n-seg base (Ultralytics) | Segmentación genérica | no disponible | 640 px | no evaluado en este test | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Dominio muy restringido: solo detecta los cinco colores de ladrillo y las cuatro de placa del banco del proyecto; no generaliza a otras piezas, colores ni escenas.
- Los fotogramas de test provienen de episodios retenidos, pero de la misma sesión, iluminación y cámara que el entrenamiento; el rendimiento fuera de ese entorno no está validado.
- Las etiquetas heredan los errores de la segmentación por color del gemelo digital, lo que puede introducir sesgos sistemáticos en clases con colores próximos.
- Mayor tasa de falsos positivos que el profesor (7 frente a 4), relevante si el pipeline tolera mal las detecciones espurias.
- Licencia AGPL-3.0 heredada de Ultralytics YOLO11: el uso comercial en productos distribuidos o en servicios en red exige cumplir las obligaciones de copyleft de la AGPL, lo que puede ser incompatible con despliegues propietarios.
- Riesgo de alucinación en el sentido de detecciones falsas en escenas fuera de distribución; no aplica el concepto de alucinación textual porque no es un modelo generativo.
- Sin soporte multilingüe ni de texto: no puede usarse para tareas de lenguaje, tool calling ni agentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peter-schaefer-robotics/brickd-brick-detector
- Código en GitHub: https://github.com/peter-schaefer-robotics/brickd
- Presentación del proyecto: https://peter-schaefer-robotics.github.io/brickd/
- Informe del proyecto (PDF): https://github.com/peter-schaefer-robotics/brickd/blob/main/docs/brickd_report.pdf
- Modelo GRAB+: https://huggingface.co/peter-schaefer-robotics/brickd-grabplus
- Modelo brickd s4: https://huggingface.co/peter-schaefer-robotics/brickd-s4-sim2real
- Modelo de inspección: https://huggingface.co/peter-schaefer-robotics/brickd-inspection
- Organización del equipo: https://huggingface.co/IntelHack
