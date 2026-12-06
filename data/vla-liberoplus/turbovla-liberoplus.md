# vla-liberoplus/turbovla-liberoplus

## Resumen

TurboVLA fine-tuned on LIBERO-Plus es un modelo de vision-lenguaje-accion (VLA) para manipulacion robotica, desarrollado por el usuario vla-liberoplus como ajuste fino del checkpoint LIBERO de TurboVLA (H-EmbodVis). Resuelve un problema concreto: la fragilidad de los modelos VLA ante variaciones de camara, iluminacion, fondo, ruido, disposicion de objetos, pose del robot y redaccion de instrucciones, que es precisamente lo que mide el benchmark LIBERO-Plus. El ajuste se realiza sobre el mismo checkpoint base sin cambiar la arquitectura, de modo que actua como sustituto directo en el codigo oficial de TurboVLA.

El modelo parte de TurboVLA, un VLA compacto de 216 millones de parametros que combina un codificador visual DINOv3 ViT-B/16 con un codificador de texto BERT-base y una cabeza de prediccion de acciones. El ajuste fino se hizo durante una epoca sobre el conjunto de entrenamiento de LIBERO-Plus (14.347 episodios, 2.238.036 pasos), con un coste de computo de 3 horas y 51 minutos en dos GPU NVIDIA A30.

Su relevancia actual radica en la relacion entre robustez y coste: mejora del 45,5 % al 68,9 % en LIBERO-Plus y del 93,8 % al 96,5 % en LIBERO estandar, manteniendo 2,56 ms por accion ejecutada y 0,43 GB de memoria GPU pico, muy por debajo de alternativas de mayor tamano como OpenVLA-OFT+ (7,5B). El repo pesa 0,9 GB y la licencia aplicable es la DINOv3 License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) con codificador visual DINOv3 ViT-B/16, codificador de texto BERT-base-uncased y cabeza de prediccion de acciones |
| Parametros totales | 216 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de texto general; el codificador de texto lee como maximo 21 tokens |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en bf16 para inferencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | DINOv3 License (license: other) |
| Formato de pesos | PyTorch (.pth), con `ema_model_state_dict` y `model_state_dict` |
| Tamano del repo | 0,9 GB |
| Entrada multimodal | Imagenes de camara + instruccion de texto |
| Salida | Tramos de 12 acciones por consulta |
| Modelo base | H-EmbodVis/TurboVLA (revision 9cdb576ed9c56039b9c1149142ed654e876bad76) |

## Arquitectura y entrenamiento

La arquitectura es la de TurboVLA sin modificaciones: un codificador visual DINOv3 ViT-B/16 (`facebook/dinov3-vitb16-pretrain-lvd1689m`) en autocast bf16, un codificador de texto BERT (`bert-base-uncased`) congelado durante el ajuste y una cabeza que predice trozos de 12 acciones. El modelo consume observaciones visuales e instrucciones en lenguaje natural y emite secuencias de acciones de control para el robot. No se trata de un transformer autoregresivo de proposito general, sino de un modelo especializado en control robotico con un presupuesto de texto muy limitado (21 tokens).

El ajuste fino se realizo durante una epoca (17.500 pasos con batch global de 128) sobre el dataset `Sylvest/libero_plus_rlds`, el mismo mix de entrenamiento que uso OpenVLA-OFT+. Se empleo AdamW con beta (0,9; 0,95), tasa de aprendizaje 5e-5 con 1.000 pasos de calentamiento y despues constante, recorte de gradiente 1.0, perdida L1 enmascarada sobre los trozos de 12 acciones y media movil exponencial (EMA) con decaimiento 0,999. El checkpoint publicado contiene los pesos EMA en el paso 17.500. No se documenta RLHF ni DPO; el entrenamiento es de imitacion supervisada sobre demostraciones.

## Capacidades

- Manipulacion robotica guiada por instrucciones en lenguaje natural: genera secuencias de acciones a partir de imagenes de camara y una orden textual.
- Robustez ante perturbaciones visuales y de escena: camara, iluminacion, fondo, ruido, disposicion de objetos y pose del robot, segun las categorias de LIBERO-Plus.
- Robustez ante variaciones de redaccion de la instruccion (categoria Language de LIBERO-Plus).
- Prediccion de trozos de 12 acciones por consulta, lo que reduce la frecuencia de inferencia.
- Ejecucion en tiempo casi real: 2,56 ms por accion ejecutada en una NVIDIA A30.
- No soporta tool calling ni function calling: es un modelo de control robotico, no un asistente conversacional.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No soporta vision generalista, audio ni generacion de texto libre; su uso esta acotado a la politica de control.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Manipulacion robotica de proposito general en laboratorio: el modelo actua como politica de control para brazos robotizados en tareas de alcance, agarre y colocacion, con instrucciones en ingles y observaciones de una camara. Su tamano de 216M permite iterar rapido en prototipos.
- Despliegue en hardware de gama media: con 0,43 GB de memoria GPU pico y 2,56 ms por accion, cabe en una sola GPU de datacenter modesta (A30) y deja margen para ejecutar el simulador o el controlador en la misma maquina.
- Evaluacion de robustez de politicas VLA: sirve como referencia para medir degradacion ante cambios de camara, luz, fondo o redaccion usando el kit de evaluacion de LIBERO-Plus, sin reentrenar desde cero.
- Investigacion en aprendizaje por imitacion: al ser un sustituto directo del checkpoint LIBERO de TurboVLA, permite comparar recetas de ajuste fino manteniendo fija la arquitectura y las estadisticas de normalizacion.
- Simulacion a gran escala en MuJoCo/robosuite: con 12 acciones por consulta y hasta 520 pasos maximos en tareas Long, el coste de inferencia es bajo frente a modelos de 7B, lo que facilita barridos de evaluacion completos.
- Base para ajuste fino en dominios roboticos propios: el checkpoint y las estadisticas de normalizacion incluidos permiten reutilizar el pipeline de entrenamiento documentado (perdida L1 enmascarada, EMA, BERT congelado) sobre nuevos datasets en formato RLDS.
- Docencia y divulgacion: el repo de 0,9 GB y los scripts publicos permiten reproducir el ajuste en menos de cuatro horas con dos A30, un coste asumible para cursos o practicas.

## Benchmarks y rendimiento

Resultados de tasa de exito (%) medidos por el autor en el cluster Turing de WPI con NVIDIA A30, una prueba por tarea.

LIBERO-Plus, instrucciones oficiales (10.030 tareas):

| Modelo | Camera | Robot | Language | Light | Background | Noise | Layout | All |
|---|---|---|---|---|---|---|---|---|
| TurboVLA publicado | 23,3 | 33,3 | 67,9 | 67,8 | 47,7 | 31,5 | 54,8 | 45,5 |
| Este modelo | 72,5 | 40,3 | 73,1 | 85,0 | 80,8 | 73,1 | 65,3 | 68,9 |
| OpenVLA-OFT+ (7,5B, referencia) | 95,3 | 28,8 | 85,7 | 94,8 | 96,4 | 94,9 | 75,2 | 80,5 |

Por suite en LIBERO-Plus: Spatial 75,6; Object 83,8; Goal 40,1; Long 77,3.

LIBERO estandar (4 suites x 10 tareas x 50 episodios):

| Modelo | Spatial | Object | Goal | Long | Media |
|---|---|---|---|---|---|
| TurboVLA publicado (medicion del autor) | 95,0 | 98,2 | 95,2 | 86,6 | 93,8 |
| Este modelo | 97,4 | 99,6 | 96,2 | 93,0 | 96,5 |

Diagnostico con instrucciones limpias en LIBERO-Plus: aproximadamente 82,1 % frente a 80,5 % de OpenVLA-OFT+ bajo el mismo tratamiento; es una reconstruccion propia, no el protocolo oficial.

Velocidad (batch 1, NVIDIA A30, bf16):

| Modelo | Por consulta | Acciones por consulta | Por accion ejecutada | Memoria GPU pico |
|---|---|---|---|---|
| Este modelo | 30,7 ms (3,5 ms preprocesado + 26,1 ms modelo) | 12 | 2,56 ms | 0,43 GB |
| OpenVLA-OFT+ (referencia) | 143,3 ms | 8 | 17,9 ms | ~15 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,43 GB de memoria GPU pico en bf16, segun medicion del autor en A30.
- GPU recomendadas: NVIDIA A30 (medida oficial); cualquier GPU con al menos 1-2 GB de VRAM libre deberia bastar para el modelo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: por el uso de memoria, si; no hay datos publicados de latencia en RTX 4090, RTX 3090 u otras tarjetas consumer.
- Opciones de despliegue: el checkpoint esta pensado para el codigo oficial de TurboVLA (evaluador LIBERO en `experiments/libero/evaluate.py`), con carga estricta de `ema_model_state_dict`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica de control.
- Latencia y throughput: 30,7 ms por consulta y 2,56 ms por accion ejecutada en A30 con batch 1; el ajuste fino no altera velocidad ni memoria respecto al TurboVLA original.
- Simulador: la evaluacion oficial usa MuJoCo 3.2.0 y robosuite 1.4.1, con 10 pasos de asentamiento y maximos de 220/280/300/520 pasos segun suite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | LIBERO-Plus (All) | LIBERO estandar (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 216M | Imagen + texto (21 tokens) | 68,9 | 96,5 | DINOv3 License | Hugging Face (repo 0,9 GB) |
| TurboVLA publicado | 216M | Imagen + texto (21 tokens) | 45,5 | 93,8 (medicion del autor) | No disponible en la informacion | Hugging Face (H-EmbodVis/TurboVLA) |
| OpenVLA-OFT+ | 7,5B | Imagen + texto | 80,5 | No disponible en la informacion | No disponible en la informacion | Referencia citada en la model card |

La comparacion muestra el compromiso central: OpenVLA-OFT+ supera en precision absoluta a este modelo en LIBERO-Plus (80,5 frente a 68,9), pero con un coste de memoria y latencia muy superior (aproximadamente 15 GB y 17,9 ms por accion frente a 0,43 GB y 2,56 ms). Frente al TurboVLA original, la mejora es sustancial en robustez sin perder precision en LIBERO estandar.

## Limitaciones y advertencias

- El modelo solo entiende instrucciones en ingles; no se documenta soporte de otros idiomas.
- El codificador de texto lee como maximo 21 tokens, lo que trunca instrucciones largas y explica parte de los fallos con las instrucciones oficiales de LIBERO-Plus, que incluyen codigos de perturbacion.
- La categoria Goal de LIBERO-Plus obtiene solo 40,1 %, muy por debajo de las demas suites; el rendimiento en tareas de objetivo abstracto es debil.
- La categoria Robot de LIBERO-Plus apenas mejora (33,3 a 40,3), lo que indica sensibilidad residual a cambios de pose del robot.
- Los resultados se midieron con una sola prueba por tarea en LIBERO-Plus, sin intervalos de confianza publicados; la variabilidad entre ejecuciones no esta caracterizada.
- Existe una discrepancia entre la medicion del autor para el TurboVLA publicado (93,8) y la cifra del paper (97,6) en LIBERO estandar, lo que exige cautela al comparar con resultados de terceros.
- La licencia DINOv3 License condiciona el uso comercial de los pesos; es necesario revisar sus terminos antes de desplegar en produccion.
- Riesgo de alucinacion en el sentido de acciones plausibles pero incorrectas: al ser una politica de imitacion, puede ejecutar movimientos no validos ante escenas fuera de distribucion.
- No es un modelo conversacional ni un asistente: no admite tool calling, agentes multi-paso ni generacion de texto.
- El checkpoint no incluye estado de optimizador ni scheduler, por lo que reanudar el entrenamiento exacto requiere reinicializar esos componentes.
- No se han publicado sesgos especificos ni evaluaciones de seguridad fisica del robot; el despliegue en hardware real requiere capas de seguridad externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vla-liberoplus/turbovla-liberoplus
- Modelo base TurboVLA: https://huggingface.co/H-EmbodVis/TurboVLA
- Codigo oficial de TurboVLA: https://github.com/H-EmbodVis/TurboVLA
- Repositorio del ajuste (codigo, resultados por tarea y analisis): https://github.com/psraynes/vla-liberoplus
- Dataset de entrenamiento: https://huggingface.co/datasets/Sylvest/libero_plus_rlds
- Paper de LIBERO-Plus: https://arxiv.org/abs/2510.13626
- Paper adicional citado en los tags: https://arxiv.org/abs/2607.27205
- Licencia DINOv3: https://huggingface.co/vla-liberoplus/turbovla-liberoplus/blob/main/DINOv3_LICENSE.md
- Codificador visual DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
