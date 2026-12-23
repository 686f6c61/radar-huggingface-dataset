# SamLegion888/brain2motion2-nano

## Resumen

brain2motion2-nano es un modelo de generacion de movimiento humano condicionado por senales EEG, desarrollado por el usuario SamLegion888 y publicado bajo licencia MIT. Concretamente, es un modelo de flow matching condicional (una variante de difusion) que recibe 8 segundos de EEG de 128 canales a 250 Hz y produce 8 segundos de movimiento de la parte superior del cuerpo a 30 fps: rotacion del pecho, posicion y rotacion de ambas munecas. La salida esta disenada para alimentar directamente un armature, de modo que la prediccion puede renderizarse sobre un personaje riggeado.

El modelo tiene 20,89 millones de parametros y una arquitectura transformer de 16 bloques con dimension 256, 8 cabezas y FFN de 1024, con RoPE (theta = 100). El codificador de EEG son dos bloques convolucionales (kernel 7, stride 4) que producen 500 tokens por ventana. El backbone generativo es flow matching condicional con interpolante lineal y 50 pasos Euler por defecto.

Es relevante porque aborda una tarea poco cubierta en el ecosistema open source: la decodificacion de movimiento a partir de biosignales con un modelo lo bastante pequeno para ejecutarse en CPU de portatil (1,8 s por ventana de 8 s a 50 pasos, 0,45 s a 10 pasos). El propio autor lo etiqueta como "research preview", por lo que debe tratarse como material de investigacion y no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (16 bloques, dim 256, 8 cabezas, FFN 1024, RoPE theta=100) con codificador convolucional de EEG y flow matching condicional |
| Parametros totales | 20.890.008 (20,89 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto textual; ventana fija de 8 s de EEG (2000 muestras a 250 Hz) que genera 240 frames a 30 fps |
| Tipos de cuantizacion | No disponible (pesos almacenados en bfloat16, muestreo en float32) |
| Idiomas soportados | No aplica (modelo de biosignal a movimiento, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), con config.json, target_stats.json y metadata.json |

## Arquitectura y entrenamiento

El modelo combina un codificador convolutional de EEG con un backbone transformer generativo. La entrada es un tensor `(batch, 128, 2000)` correspondiente a 128 canales de cuero cabelludo a 250 Hz durante 8 segundos. El codificador aplica dos bloques convolucionales con kernel 7 y stride 4, produciendo 500 tokens por ventana. Esos tokens se usan como condicionamiento: las claves y valores se calculan una sola vez por ventana y se reutilizan en cada paso de muestreo, lo que reduce el coste computacional del proceso iterativo.

La parte generativa es flow matching condicional con interpolante lineal y 50 pasos Euler por defecto. El checkpoint corresponde a la epoca 5 de 5 (paso 5930), seleccionado por perdida de validacion. El entrenamiento se realizo sobre HumanCOIN, nivel de cognicion L3. El preprocesado de entrada incluye: descarte de canales auxiliares (VEOG, HEOG, EKG, EMG), remuestreo a 250 Hz por interpolacion lineal, filtro Butterworth de cuarto orden 0,5-45 Hz en fase cero, notch de 50 Hz con Q 30 y estandarizacion por canal sobre toda la grabacion con recorte a +-6. Como la entrada se estandariza por grabacion, la amplitud absoluta del EEG no importa, pero el orden de canales si.

## Capacidades

- Generacion de movimiento de la parte superior del cuerpo condicionada por EEG: rotacion del pecho (6-D), posicion de muneca izquierda y derecha (metros relativos al pecho) y rotacion de ambas manos (6-D).
- Salida a 30 fps durante 8 segundos (240 frames) por ventana de entrada.
- Representacion de rotaciones 6-D de Zhou et al. (2019), convertible a matriz de rotacion mediante ortonormalizacion de Gram-Schmidt.
- Procesamiento de ventanas deslizantes con solapamiento y cross-fade para cubrir grabaciones mas largas que 8 segundos.
- Promediado de multiples muestras por ventana (por ejemplo, 4) para reducir el jitter entre frames.
- Inferencia en CPU de portatil, sin requerir GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en interfaces cerebro-computadora: el modelo permite mapear directamente senales EEG de 128 canales a movimiento corporal, util para estudiar correlaciones entre actividad cortical y cinematica en laboratorio.
- Rehabilitacion y prototipado de neuroprotesis: sirve como base para experimentos de decodificacion de intencion motora en entornos controlados, con la ventaja de que la salida ya esta en formato de rotaciones y posiciones listas para un rig.
- Animacion de personajes controlada por biosignales: la salida 6-D y las posiciones de muneca pueden volcarse directamente a un armature en motores como Unity o Blender tras convertir las rotaciones a matrices.
- Generacion de datasets sinteticos de movimiento condicionado por EEG: al ser un modelo pequeno y rapido en CPU, permite generar pares EEG-movimiento a gran escala para aumentar datos de entrenamiento de otros modelos.
- Demos interactivas y arte generativo: la latencia de 0,45 s a 10 pasos hace viable una demo en tiempo casi real sobre portatil para visualizacion de movimiento reactivo a biosignales.
- Validacion de pipelines de preprocesado de EEG: el modelo exige un preprocesado muy concreto (filtros, notch, estandarizacion, orden de canales), por lo que sirve como banco de pruebas para verificar que un pipeline de adquisicion produce entradas compatibles.
- Benchmarking de metodos de flow matching en dominios de biosignal: al ser codigo y pesos abiertos con configuracion explicita, es un punto de partida reproducible para comparar variantes de muestreo (numero de pasos Euler, promediado de muestras).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de inferencia: 1,8 s por ventana de 8 segundos en CPU de portatil con 50 pasos de muestreo, y 0,45 s con 10 pasos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 20,89 M de parametros en bfloat16, los pesos ocupan aproximadamente 42 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican. Cualquier GPU con soporte PyTorch (RTX 3060 o superior, A100, H100) es mas que suficiente; el modelo esta disenado para funcionar en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: el modelo se carga con PyTorch y safetensors mediante la libreria `brain2motion` incluida en el repositorio (`src/brain2motion/humancoin/model.py`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,8 s por ventana de 8 s a 50 pasos Euler en CPU de portatil; 0,45 s a 10 pasos. El muestreo se realiza en float32 aunque los pesos esten en bfloat16.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (decodificacion EEG a movimiento humano con flow matching).

## Limitaciones y advertencias

- Es un "research preview" segun el propio autor; no debe usarse como componente de produccion sin validacion exhaustiva.
- La salida siempre predice una ventana que empieza en el mismo instante que la ventana de EEG recibida; el modelo no sabe donde se situa esa ventana dentro de una grabacion mas larga, lo que obliga a usar ventanas deslizantes con cross-fade para grabaciones largas.
- El orden de los canales EEG es critico: si se permutan los canales, la prediccion deja de ser valida. Los canales auxiliares (VEOG, HEOG, EKG, EMG) deben descartarse antes de la inferencia.
- El preprocesado es obligatorio y muy especifico (remuestreo a 250 Hz, Butterworth 0,5-45 Hz en fase cero, notch 50 Hz, estandarizacion por canal con recorte a +-6); saltarse algun paso degrada la calidad de la salida.
- El jitter entre frames es un problema conocido: la model card recomienda promediar 4 muestras por ventana y aplicar cross-fade con ventana de Hanning en solapamientos.
- Entrenado solo sobre HumanCOIN (nivel L3); la generalizacion a otros conjuntos de EEG, montajes de electrodos o poblaciones no esta documentada.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones cuantitativas de calidad del movimiento en la informacion disponible.
- Licencia MIT: permite uso comercial, pero al ser un research preview conviene revisar el estado de validacion antes de integrarlo en productos.
- El modelo no procesa texto ni lenguaje, por lo que no aplican consideraciones de idioma, pero tampoco ofrece capacidades de razonamiento o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/SamLegion888/brain2motion2-nano
- Paper referenciado en tags: arxiv:2611.26434 (no se proporciona URL directa en la informacion disponible)
- Repositorio de codigo: incluido en el propio repo de Hugging Face bajo `src/brain2motion/`
