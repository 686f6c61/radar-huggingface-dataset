# zd1949/ZoeInside-WM

## Resumen

ZoeInside-WM es un modelo del mundo (world model) en vídeo condicionado por geometría y acciones, diseñado para manipulación robótica bimanual. Lo publica el usuario zd1949 en Hugging Face y se distribuye como pesos de inferencia en PyTorch asociados al proyecto WorldOracle; la model card remite a un informe técnico en el repositorio de GitHub del proyecto. Su propósito es predecir cómo evolucionarán las escenas visuales dadas observaciones y comandos de acción, lo que permite evaluar políticas robóticas en simulación antes de llevarlas a un robot físico.

La arquitectura indicada por el autor es Cosmos-Predict2.5-2B con una capa de condicionamiento geométrico y de acciones: un transformer de 2.000 millones de parámetros orientado a generación de vídeo, no un LLM generalista. No se especifican la longitud de contexto en tokens ni los datos de entrenamiento en la información disponible. El repositorio ocupa 21,4 GB y contiene checkpoints EMA en FP32 y BF16 para dos robots, AgiBot G2 y YAM.

Es relevante ahora porque combina generación de vídeo de alta fidelidad con condicionamiento por acciones para tareas de manipulación, un nicho donde la mayoría de world models publicados no ofrecen checkpoints prácticos de 2B parámetros para evaluación offline. Aun así, el autor advierte explícitamente de que estos pesos no constituyen un pipeline independiente ni prueban que una acción sea segura de ejecutar en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de generación de vídeo Cosmos-Predict2.5-2B con condicionamiento por geometría y acciones (detalles internos no disponibles) |
| Parametros totales | 2B (escala declarada por el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventanas de rollout de 81 fotogramas, con 1 observación inicial y 5 fotogramas de historial en ventanas posteriores |
| Tipos de cuantizacion | No se publican cuantizaciones: solo pesos FP32 originales y conversiones BF16 |
| Idiomas soportados | Inglés (etiqueta de idioma en la model card) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`): `agibot/sv5k_ema.pt`, `agibot/mv11k_ema.pt`, `yam/mv5k50_6k50_ema.pt` y sus variantes `_bf16.pt` |
| Pipeline declarado | `robotics` |
| Librería | `pytorch` |
| Resolución de entrada | AgiBot G2: 640 × 400 (cámara principal) y 512 × 432 con relleno (tres cámaras); YAM: 512 × 384 por vista (tres cámaras) |
| Pasos de muestreo | 35 pasos, semilla base 17 |
| Tamano del repositorio | 21,4 GB |

## Arquitectura y entrenamiento

El autor describe ZoeInside-WM como un world model de vídeo condicionado por geometría y dirigido por acciones, pensado para manipulación bimanual, y el propio modelo se publica a escala 2B bajo la arquitectura Cosmos-Predict2.5-2B. Esto implica un modelo de difusión o flow matching de vídeo con un backbone transformer, aunque la model card no detalla el número de bloques, la variante concreta de atención ni el esquema temporal. El condicionamiento geométrico y por acciones no se describe internamente; el repositorio indica que requiere normalización de acciones, geometría del robot, calibración de cámaras y encoders auxiliares.

No hay información sobre volumen de datos de entrenamiento, composición del dataset, ni sobre si se aplicó RLHF, DPO u otro ajuste por preferencias. Sí se indica una innovación operativa: los checkpoints liberados son media móvil exponencial (EMA) de los pesos, unificados en un blend a partes iguales de los parámetros EMA de 5k y 6k para el robot YAM, y reutilizados entre los modos Core, Policy y Long del proyecto (el par AgiBot cubre Core, Policy y Long; el blend YAM cubre Core y Long). El paquete de evaluación emplea las dos vistas de muñeca del checkpoint `mv11k_ema.pt`. Los rollouts se generan con ventanas de 81 fotogramas, una observación inicial y cinco fotogramas de historial en ventanas consecutivas, con 35 pasos de muestreo y semilla base 17.

## Capacidades

- Predicción de vídeo futuro a partir de una observación inicial y de comandos de acción, en episodios de 81 fotogramas con ventanas deslizantes.
- Modelado de manipulación bimanual para dos plataformas robóticas: AgiBot G2 y YAM.
- Predicción de una sola cámara (checkpoint `agibot/sv5k_ema.pt`, cámara principal a 640 × 400) y de tres cámaras de forma conjunta (checkpoints multivista).
- Condicionamiento geométrico y cinemático mediado por calibración de cámaras y geometría del robot.
- Evaluación comparativa de políticas dentro del proyecto WorldOracle (modos Core, Policy y Long).
- Generación estocástica reproducible dado el entorno de muestreo (35 pasos, semilla base 17).
- No se documentan capacidades de texto, razonamiento simbólico, tool calling, agentes ni visión generalista; el modelo es específico de vídeo robótico.

## Casos de uso

- Evaluación offline de políticas de manipulación: el modelo genera rollouts de vídeo de 81 fotogramas condicionados por las acciones propuestas, permitiendo comparar políticas candidatas (modo Policy) sin acceder a hardware físico.
- Predicción multivista para planificación robótica: usando `agibot/mv11k_ema.pt` o el blend YAM se obtienen predicciones conjuntas de tres cámaras, útiles para razonar sobre la visibilidad de objetos y el contacto en tareas bimanuales.
- Análisis de trayectorias a largo plazo: la combinación de ventanas con 5 fotogramas de historial permite extender predicciones más allá de una ventana única, útil para estudiar cómo se degrada la coherencia temporal en episodios largos (modo Long).
- Investigación en world models para robótica: reproducción de experimentos de WorldOracle y de TriWorldBench (aunque los pesos específicos de TriWorldBench no están incluidos) con un checkpoint de 2B parámetros.
- Construcción de datasets sintéticos de vídeo: generar observaciones sintéticas etiquetadas por acción para ampliar datasets de entrenamiento o de simulación, con la precaución de validar contactos y movimientos de objetos.
- Prototipado de entornos de simulación por aprendizaje: integrar el modelo como emulador visual de un robot bimanual de cara a experimentar con control predictivo antes de abordar la simulación física completa.
- Verificación de calibración y pipeline de inferencia: usar los checkpoints para validar encoders, calibraciones de cámara y normalización de acciones en un entorno de desarrollo, dada la sensibilidad declarada a todos estos componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas de calidad de predicción (por ejemplo, FVD, PSNR, error de trayectoria o tareas de manipulación con éxito) ni comparaciones cuantitativas con otros world models; remite al informe técnico externo para los detalles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño, un modelo de 2B parámetros en BF16 ocupa del orden de 4 GB de pesos, a lo que hay que sumar decodificador de vídeo, encoders auxiliares y el estado de las 81 ventanas de generación; sin datos del autor no se puede acotar con precisión el pico de memoria para rollouts multivista.
- GPU recomendadas: no disponibles en la información proporcionada. Dado el formato BF16 y la generación de vídeo a 35 pasos de muestreo, se espera un uso más cómodo en GPU de centro de datos (A100, H100) que en consumer, pero el autor no publica cifras.
- Encaje en GPU consumer: no se indica; el repo de 21,4 GB y la inferencia de vídeo a 35 pasos sugieren que una RTX 4090 (24 GB) podría ser insuficiente en los modos multivista, aunque no hay confirmación del autor.
- Opciones de despliegue: no se publican servidores tipo vLLM, TGI, Ollama o llama.cpp; el modelo depende de un runtime de inferencia propio asociado a la arquitectura Cosmos-Predict2.5-2B, de normalización, calibración y encoders específicos, y no es un pipeline independiente.
- Latencia y throughput: no disponibles.
- Almacenamiento y carga: los checkpoints EMA originales en FP32 coexisten con las versiones BF16, lo que exige espacio en disco y una verificación SHA-256 coherente con la conversión cuando se use un loader que compruebe hashes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZoeInside-WM | 2B | Rollouts de 81 fotogramas | No disponible | Hugging Face, inferencia offline con runtime propio | World model de vídeo bimanual condicionado por geometría y acciones |
| Cosmos-Predict2.5-2B | 2B (arquitectura base) | No aplica como LLM | No disponible en esta ficha | Publicado por NVIDIA como base de modelos de vídeo | Es la arquitectura que ZoeInside-WM extiende; no sirve como alternativa directa para manipulación condicionada por acciones |
| WorldOracle | No disponible | No disponible | No disponible | Mencionado en el repositorio del proyecto | Marco de evaluación del autor; ZoeInside-WM son los pesos EMA que utiliza |
| TriWorldBench | No disponible | No disponible | No disponible | No incluida en este repositorio | El autor indica que sus pesos no forman parte de esta release |

No se proporcionan datos cuantitativos de rendimiento para realizar una comparativa frente a modelos de robótica o world models de otra procedencia, por lo que la comparación se limita a arquitectura base, disponibilidad y tareas.

## Limitaciones y advertencias

- Generación imprecisa de contactos y movimientos de objetos, especialmente en rollouts largos, según advierte el propio autor.
- Las predicciones no implican que una acción sea segura de ejecutar en un robot real: el modelo está pensado para predicción y evaluación offline, no para control en bucle cerrado sin validación adicional.
- No es un pipeline independiente: requiere arquitectura Cosmos-Predict2.5-2B adaptada, normalización de acciones, geometría del robot, calibración de cámaras y encoders de soporte.
- La release solo contiene pesos de inferencia: no incluye estados de optimizador, datasets de entrenamiento, runtime de inferencia propio ni los pesos separados de TriWorldBench.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución; conviene contactar al autor antes de integrarlo en productos.
- Equivalencia BF16: el autor declara que los tensores FP32 se convirtieron a BF16 con verificación de tipos y valores finitos, pero no se ha evaluado la equivalencia de vídeo píxel a píxel en un rollout emparejado.
- Reproducibilidad: requiere coincidir con runtime, normalización, calibración, assets, semillas y entorno de muestreo; los metadatos de checksum deben regenerarse si el loader verifica SHA-256.
- Idiomas: etiqueta `en`; no hay indicación de capacidades multilingües.
- Sesgos: no se documentan en la información disponible; no obstante, los datasets de robótica suelen estar sesgados hacia escenas de laboratorio y objetos de entrenamiento, por lo que se recomienda validación en entornos objetivos.
- Cero descargas y cero valoraciones en Hugging Face en el momento de redactar: modelo recién publicado, con validación externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/zd1949/ZoeInside-WM
- Proyecto e informe técnico (GitHub): https://github.com/zhudongwork/ZoeInside-WM
