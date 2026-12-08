# Xylolabs/Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Sico-GUI-9B desarrollado por Microsoft Sico, un agente de interfaz grafica (GUI agent) especializado en Android. El modelo observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version GGUF, publicada por Xylolabs, permite ejecutar el modelo en runtimes de inferencia locales compatibles con llama.cpp, algo imposible con los pesos originales en BF16.

El modelo base parte de Qwen3.5-9B y se ha afinado mediante siete rondas de un proceso de coevolucion datos-modelo (Data-Model Co-Evolution) que Microsoft describe en su paper de Sico-GUI. Cuenta con 8.953.803.264 parametros y una longitud de contexto de 262.144 tokens, lo que le permite mantener el historial completo de una sesion de agente con multiples pasos intermedios.

La relevancia de esta publicacion radica en que Xylolabs aplica un pipeline de cuantizacion propio (Full-Hessian Block-OBS + Intra-Block GPTQ) con metricas de divergencia KL medidas contra la referencia BF16 en GPU completa, algo poco habitual en releases GGUF. Ademas incluye los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` necesarios para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Modelo base | microsoft/Sico-GUI-9B (fine-tune de Qwen/Qwen3.5-9B) |
| Fecha de publicacion | 5 de diciembre de 2026 |
| Tamano del repo | 63,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only multimodal que procesa texto e imagenes como entrada y genera texto como salida. La entrada consiste en la tarea del usuario, la captura de pantalla actual y resumenes de los pasos previos; la salida es un bloque de razonamiento seguido de un resumen del paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El contexto de 262.144 tokens permite acumular decenas de pasos de interaccion sin truncar el historial.

El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total, distribuidos en siete rondas de coevolucion datos-modelo. En cada ronda, un modelo mas potente explora trayectorias adicionales que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, generando nuevas tareas y datos de entrenamiento para la siguiente iteracion. El fine-tune parte de Qwen3.5-9B y se publica bajo licencia MIT.

La cuantizacion de Xylolabs emplea Full-Hessian Block-OBS combinado con GPTQ intra-bloque, con metricas de divergencia KL y acuerdo top-1 medidas contra la referencia BF16 en GPU completa (control de auto-KL de 0,000000). Se incluyen los proyectores multimodales en dos precisiones para preservar la calidad de la vision.

## Capacidades

- Razonamiento visual sobre capturas de pantalla de Android: interpreta la jerarquia de la interfaz, identifica elementos interactivos y planifica acciones.
- Emision de acciones estructuradas: tap, type, scroll, navigate y answer, serializadas como JSON con etiquetas XML.
- Razonamiento multi-paso con resumen de estado intermedio: genera un bloque de razonamiento y un resumen antes de cada accion.
- Ejecucion autonoma de tareas end-to-end en aplicaciones Android.
- Soporte de tool calling mediante el bloque de llamada a herramienta con accion JSON.
- Capacidad conversacional para responder preguntas dentro del flujo de la tarea.
- Procesamiento de imagenes mediante los proyectores mmproj incluidos (BF16 y Q8_0).
- Contexto largo de 262.144 tokens para mantener historiales de interaccion extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede ejecutar flujos de prueba end-to-end sobre la app real observando capturas, reduciendo el mantenimiento de scripts de UI testing fragiles ante cambios de layout.
- Agentes de accesibilidad: interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras o visuales, traduciendo instrucciones en lenguaje natural a taps y escritura concretos.
- Asistencia remota a usuarios: un agente que navega por los ajustes del telefono para completar configuraciones guiadas (activar opciones, instalar apps, gestionar cuentas) con resumen de cada paso.
- RPA movil en entornos empresariales: automatizar tareas repetitivas en apps corporativas Android (registro de gastos, aprobacion de formularios) con trazabilidad del razonamiento en cada paso.
- Extraccion de informacion desde pantallas: usar la accion "answer" para leer datos visibles en la interfaz y devolverlos estructurados, util en pipelines de scraping controlado sobre apps.
- Generacion de datos de entrenamiento para agentes GUI: el modelo puede generar trayectorias etiquetadas que alimenten el ciclo de coevolucion datos-modelo descrito por Microsoft.
- Despliegue en local con privacidad: al ejecutarse en GGUF sobre llama.cpp, permite procesar capturas de pantalla sensibles sin enviarlas a servicios en la nube.

## Benchmarks y rendimiento

Xylolabs publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a la referencia BF16), no benchmarks de tareas GUI como AndroidWorld o similares.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,52 GB | 0,199712 | 80,67% | 0,160298 | 0,186978 | 81,41% | 6/7 |
| IQ3_XXS | 4,14 GB | 0,094352 | 86,21% | 0,074334 | 0,089381 | 86,96% | 7/7 |
| IQ3_XS | 4,25 GB | 0,091607 | 86,22% | 0,071783 | 0,086133 | 87,30% | 7/7 |
| Q3_K_M | 4,43 GB | 0,084603 | 86,71% | 0,067749 | 0,078424 | 87,58% | 7/7 |
| IQ3_M | 4,83 GB | 0,054202 | 89,22% | 0,044486 | 0,050598 | 90,08% | 6/7 |
| IQ4_XS | 5,22 GB | 0,027081 | 93,05% | 0,019904 | 0,022109 | 93,36% | 7/7 |
| IQ4_NL | 5,79 GB | 0,019130 | 93,99% | 0,014631 | 0,017040 | 94,43% | 7/7 |
| Q4_K_M | 5,79 GB | 0,017789 | 94,66% | 0,012566 | 0,015337 | 94,88% | 6/7 |
| Q5_K_M | 6,87 GB | 0,007015 | 96,81% | 0,004523 | 0,004830 | 96,91% | 6/7 |
| Q6_K | 7,78 GB | 0,003916 | 97,52% | 0,002961 | 0,002382 | 97,69% | 6/7 |
| Q8_0 | 9,53 GB | 0,002765 | 98,32% | 0,001541 | 0,001251 | 98,23% | 6/7 |

No se han publicado resultados de benchmarks de tareas GUI (por ejemplo, tasas de exito en AndroidWorld) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con IQ3_XXS o IQ3_XS, 5-6 GB con IQ4_XS o Q4_K_M, 7-8 GB con Q5_K_M o Q6_K y unos 10 GB con Q8_0, a los que hay que sumar el proyector mmproj (BF16 o Q8_0) y el espacio de contexto KV cache.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para cuantizaciones medias; A100 o H100 para Q8_0 con contexto largo.
- Cabe en GPU de consumo: si, en GPU con 8 GB o mas para cuantizaciones IQ4_XS en adelante; las cuantizaciones IQ2/IQ3 caben en tarjetas de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime que soporte el modelo base microsoft/Sico-GUI-9B con proyectores mmproj. El modelo esta marcado como compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. El contexto de 262.144 tokens incrementa significativamente el consumo de KV cache en sesiones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Sico-GUI-9B (este) | 9B | 262.144 | MIT | Agente GUI Android, multimodal, 7 rondas de coevolucion |
| Sico-GUI-4B | 4B | No disponible | MIT | Misma familia, menor tamano y menor coste de inferencia |
| Sico-GUI-2B | 2B | No disponible | MIT | Misma familia, orientado a despliegue muy ligero |
| Sico-GUI-0.8B | 0,8B | No disponible | MIT | Misma familia, el mas pequeno |

No se dispone de datos de benchmarks de tareas GUI para comparar el rendimiento relativo entre tamanos de la familia Sico-GUI en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en control de interfaz Android; su uso fuera de ese dominio (texto general, codigo, matematicas) no esta validado y probablemente sea deficiente frente a un modelo generalista de 9B.
- Riesgo de alucinacion en la interpretacion de capturas: puede identificar elementos inexistentes o malinterpretar estados de la interfaz, ejecutando acciones erroneas.
- Las acciones emitidas (tap, type, scroll) tienen efectos reales sobre el dispositivo; en produccion es imprescindible sandboxing, confirmacion humana en acciones destructivas y limites de permisos.
- La cuantizacion introduce degradacion medible: IQ2_M cae a 80,67% de acuerdo top-1 frente a BF16, por lo que para tareas criticas conviene Q4_K_M o superior.
- Los idiomas soportados no estan documentados; el rendimiento multilingue es incierto.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que conviene verificar.
- El contexto de 262.144 tokens requiere mucha memoria KV; en GPU de consumo habra que limitar la ventana practica.
- No se han publicado tasas de exito en benchmarks de agentes GUI en la informacion disponible, por lo que la fiabilidad end-to-end no esta cuantificada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Familia Sico-GUI (coleccion): https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
