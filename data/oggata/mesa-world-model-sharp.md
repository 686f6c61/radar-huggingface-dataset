# oggata/mesa-world-model-sharp

## Resumen

MESA World Model es un modelo de mundo (world model) condicionado por acciones desarrollado por el usuario oggata sobre el simulador multiagente MESA (Multi Entity Simulation Architecture), una ciudad procedural emitida en directo 24 horas en YouTube. El modelo aprende la dinamica de la vista en primera persona de un residente que camina por la ciudad: dado un contexto de tres fotogramas en primera persona y una accion discreta (avanzar, girar a la izquierda, girar a la derecha o retroceder), predice el siguiente estado visual. La prediccion no se hace en pixeles sino en el espacio de caracteristicas de un codificador DINOv2 ViT-S/14 congelado, siguiendo la receta DINO-WM.

Se trata de un modelo pequeno y especializado: el Transformer de dinamica directa tiene unos 11 millones de parametros entrenables, con anchura 384, 6 capas y 8 cabezas de atencion, y opera sobre 768 tokens (3 fotogramas de 16x16 parches). Incluye ademas una cabeza de dinamica inversa que recupera la accion entre dos fotogramas y un decodificador que reconstruye imagenes de 128x128 para visualizar el "sueno" del modelo. No es un modelo de lenguaje ni un modelo generativo de proposito general; es una pieza de investigacion en model-based planning y simulacion aprendida.

Su relevancia actual reside en que demuestra que un world model de ~11M de parametros puede sustituir a un renderer para planificar en imaginacion (CEM + MPC) y generalizar a ciudades no vistas durante el entrenamiento, con un coste de entrenamiento de 40-60 minutos en una A100 y capacidad de ejecucion en CPU. La licencia Apache 2.0 y su tamano lo hacen accesible para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm para dinamica directa; DINOv2 ViT-S/14 congelado como codificador; cabeza de dinamica inversa; decodificador de imagenes |
| Parametros totales | 11,0M entrenables en el world model (el encoder DINOv2 de 21M se carga aparte y esta congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3 fotogramas (768 tokens de 384 dimensiones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y japones (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (libreria pytorch) |

## Arquitectura y entrenamiento

El pipeline se compone de cuatro modulos. El codificador es DINOv2 ViT-S/14 (`dinov2_vits14`), congelado y cargado desde `torch.hub`, que convierte una imagen de 224x224 en 16x16 tokens de parche de 384 dimensiones. El world model de dinamica directa es un Transformer encoder pre-norm de anchura 384, 6 capas y 8 cabezas, con 11,0M de parametros, que recibe un contexto de 3 fotogramas (768 tokens); la embedding de la accion se suma a cada token y una mascara causal a nivel de fotograma permite que el fotograma i atienda solo a los fotogramas 0..i. La prediccion se formula como un residuo sobre el estado actual. Una cabeza de dinamica inversa recupera la accion a partir del par (z_t, z_{t+1}), y un decodificador reconstruye imagenes de 128x128 exclusivamente para visualizar la imaginacion, nunca para planificar.

El entrenamiento se realizo desde cero sobre 64 ciudades generadas proceduralmente y se evaluo en 16 ciudades no vistas, lo que obliga al modelo a aprender como se desplaza la vista al caminar o girar en lugar de memorizar un mapa. El pipeline completo se entrena en un cuaderno de Colab en aproximadamente 40-60 minutos sobre una A100. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion principal es el uso de un simulador aprendido en el espacio latente de DINOv2 para planificacion por busqueda (CEM + MPC) en imaginacion.

## Capacidades

- Prediccion de video en primera persona condicionada por accion: dado el contexto de 3 fotogramas y una accion, genera el siguiente estado visual en el espacio de caracteristicas de DINOv2.
- Dinamica directa: encadenamiento de predicciones para "caminar" por la ciudad dentro de la imaginacion del modelo.
- Dinamica inversa: recuperacion de la accion tomada entre dos fotogramas (video a accion).
- Planificacion en imaginacion: busqueda de secuencias de acciones con CEM + MPC a partir de una imagen objetivo, ejecutables despues en el entorno real.
- Generalizacion a entornos no vistos: entrenado en 64 ciudades y evaluado en 16 ciudades nuevas.
- Reconstruccion visual: el decodificador genera imagenes de 128x128 para inspeccionar las predicciones.
- No soporta tool calling, function calling, agentes multi-paso basados en texto ni razonamiento linguistico: no es un modelo de lenguaje.
- Capacidades multilingues: no aplica al procesamiento de texto; las etiquetas de idioma de la model card (en, ja) se refieren a la documentacion y al contexto del proyecto.

## Casos de uso

- Investigacion en world models: reproduccion del recipe DINO-WM con un modelo de 11M de parametros para estudiar dinamica aprendida y planificacion en espacio latente sin necesidad de infraestructura grande.
- Planificacion basada en modelo (model-based planning): usar CEM + MPC sobre las predicciones del modelo para encontrar secuencias de acciones que alcancen una imagen objetivo y ejecutarlas en el simulador real.
- Simulacion aprendida de entornos: sustituir el renderer por el world model para generar trayectorias visuales de un agente en la ciudad, util para prototipado de mecanicas de navegacion.
- Evaluacion de generalizacion: comparar el comportamiento del modelo en ciudades vistas y no vistas para medir hasta que punto aprende la dinamica del movimiento frente a la memorizacion del mapa.
- Educacion y divulgacion: el Space de demostracion permite comparar en el navegador el renderer real y la imaginacion del modelo lado a lado, util para explicar conceptos de world models y planificacion.
- Generacion de datos sinteticos de navegacion: producir secuencias de vistas en primera persona condicionadas por acciones para aumentar datasets de entrenamiento de agentes de navegacion.
- Analisis de acumulacion de error: con la opcion de "re-imaginar" desactivada, el modelo permite estudiar como crecen los errores al encadenar predicciones, relevante para disenar estrategias de correccion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente la generalizacion a 16 ciudades no vistas y la viabilidad de planificacion en imaginacion, pero no incluye metricas numericas (PSNR, SSIM, error de prediccion latente, tasas de exito de planificacion, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el world model de 11M de parametros ocupa decenas de MB en fp32, y el encoder DINOv2 ViT-S/14 congelado anade 21M de parametros. El conjunto cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una RTX 3060 o superior sobra. Para entrenamiento desde cero, la model card indica una A100 en 40-60 minutos.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas; tambien se ejecuta en CPU (el Space de demostracion funciona en CPU gratuito).
- Opciones de despliegue: PyTorch nativo, Hugging Face Spaces (el propio autor publica un Space que carga los pesos de este repositorio), descarga via `torch.hub` para el encoder DINOv2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles de forma numerica; la model card solo indica que el pipeline es lo bastante ligero para un Space de CPU gratuito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MESA World Model (este) | 11,0M entrenables (+21M encoder congelado) | 3 fotogramas (768 tokens) | World model condicionado por accion sobre DINOv2 | Apache 2.0 | Hugging Face, Space, GitHub |
| DINO-WM (recipe de referencia, arXiv:2411.04983) | No disponible en la informacion | No disponible | World model en espacio DINOv2 para planificacion | No disponible en la informacion | Paper |
| DINOv2 ViT-S/14 (encoder base) | 21M | No aplica (vision) | Codificador visual auto-supervisado | No disponible en la informacion | `torch.hub`, Hugging Face |

No se dispone de datos numericos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparativa se limita a tamano, tipo y licencia segun la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de lenguaje ni un generador de imagenes de proposito general; su uso esta restringido a simulacion y planificacion en el dominio MESA.
- Dominio cerrado: entrenado exclusivamente con vistas en primera persona de ciudades generadas por el generador de mapas MESA y `mesa-clouds-renderer`; no se garantiza su comportamiento fuera de ese dominio.
- Acciones discretas limitadas: solo cuatro acciones (avanzar, izquierda, derecha, retroceder); no cubre movimiento continuo ni otras interacciones.
- Contexto corto: 3 fotogramas limitan la coherencia temporal y favorecen la acumulacion de error al encadenar predicciones, como reconoce la propia model card.
- Resolucion baja del decodificador: las imagenes reconstruidas son de 128x128 y solo sirven para visualizacion, no para planificacion.
- Riesgo de alucinacion visual: al predecir en espacio latente, el modelo puede generar estados plausibles pero incorrectos, especialmente en trayectorias largas.
- Sesgos: no documentados en la informacion disponible; al derivarse de un generador procedural concreto, puede heredar sesgos de diseno del entorno (tipologias de edificios, texturas, distribucion de la ciudad).
- Licencia Apache 2.0: permite uso comercial, pero el encoder DINOv2 se carga desde `torch.hub` y su licencia debe verificarse por separado.
- Ausencia de benchmarks publicados: no hay metricas numericas que permitan validar afirmaciones de rendimiento en produccion.
- El repositorio pesa 0,1 GB y tiene pocas descargas (114) y ningun like, lo que sugiere un proyecto de investigacion personal sin validacion externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/oggata/mesa-world-model-sharp
- Perfil del autor en Hugging Face: https://huggingface.co/oggata
- Demo (Space): https://huggingface.co/spaces/oggata/mesa-world-model-sim
- GitHub del renderer: https://github.com/oggata/mesa-clouds-renderer
- Blog (Zenn): https://zenn.dev/oggata/books/fccaa80b4c38bb
- Video demo: https://www.youtube.com/watch?v=jidF7Oky-XU
- Directo 24/7 en YouTube: https://www.youtube.com/live/MXz9-ZCeH6w
- Paper DINO-WM: https://arxiv.org/abs/2411.04983
- Paper DINOv2: https://arxiv.org/abs/2304.07193
