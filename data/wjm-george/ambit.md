# WJM-George/AMBIT

## Resumen

AMBIT es un modelo de generación y edición de audio espacial guiado por texto, desarrollado por WJM-George. Su especialidad es producir y modificar audio en formato First-Order Ambisonics (FOA), un formato de audio de tres grados de libertad que codifica la direccionalidad del sonido en cuatro canales. El modelo resuelve un problema concreto: la mayoría de los modelos texto-a-audio generan audio estéreo o mono sin información posicional, mientras que AMBIT permite especificar mediante lenguaje natural no solo qué suena, sino dónde está situado y cómo se mueve cada fuente en el espacio.

La arquitectura combina un backbone Transformer compartido entre un módulo autorregresivo (AR) y un Diffusion Transformer (DiT), un esquema que el autor denomina "transfusion". El modelo usa un plan de escena (ScenePlan) tokenizado como representación intermedia, que se genera primero y luego se renderiza a audio FOA mediante un VAE de audio. Con aproximadamente 399 millones de parámetros en el checkpoint principal, es un modelo compacto orientado a investigación y prototipado más que a producción a gran escala.

Es relevante ahora porque el audio espacial está cobrando peso en entornos de realidad extendida, cine inmersivo y experiencias interactivas, y AMBIT ofrece una interfaz puramente textual para controlar posiciones (azimut, elevación, distancia) y trayectorias de fuentes sonoras, algo poco habitual en modelos abiertos. Su licencia MIT y la publicación de código, demo y paper facilitan la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido con cabeza autorregresiva (AR) y Diffusion Transformer (DiT), esquema "transfusion"; VAE de audio FOA para codificacion/decodificacion |
| Parametros totales | 399.012.140 (checkpoint principal `model.safetensors`; el repo incluye ademas VAE y encoders de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bfloat16 segun requisitos de inferencia) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT (componentes de terceros conservan sus licencias en `LICENSES/`) |
| Formato de pesos | safetensors (`model.safetensors`, `vae.safetensors`) mas JSON de configuracion y assets de codec/encoders |

## Arquitectura y entrenamiento

AMBIT emplea un backbone Transformer unico compartido entre dos etapas: un modulo autorregresivo que genera un ScenePlan (una representacion estructurada y tokenizada de las fuentes sonoras, sus descripciones y sus propiedades espaciales) y un Diffusion Transformer que renderiza ese plan a audio FOA. El audio se procesa mediante un VAE dedicado a FOA con entrada de cuatro canales en orden W, Y, Z, X, muestreo de 44,1 kHz y convencion ACN/SN3D. El modelo integra encoders de texto (incluido un encoder CLAP propio, "AMBIT CLAP") para la condicion textual y un encoder de planificador para el ScenePlan.

La edicion reutiliza el mismo modelo: se toma una referencia FOA y una instruccion textual que puede reespecificar posiciones (por ejemplo, azimut, elevacion y distancia) o trayectorias, y el modelo regenera el audio respetando las fuentes que se piden conservar. El proyecto construye sobre stable-audio-tools de Stability AI. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion texto-a-audio espacial en formato First-Order Ambisonics (FOA) de cuatro canales.
- Edicion de audio FOA existente guiada por texto, incluyendo recolocacion de fuentes (azimut, elevacion, distancia).
- Control de trayectorias y movimiento de fuentes sonoras descritas en lenguaje natural.
- Composicion multi-fuente: varias fuentes simultaneas con descripciones y posiciones independientes.
- Generacion de un ScenePlan estructurado junto al audio, util para inspeccion o post-proceso.
- Condicionamiento mediante encoder de texto y CLAP especifico del modelo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan modos de "thinking", vision ni audio de entrada mas alla de la referencia FOA para edicion.

## Casos de uso

- Prototipado de experiencias XR y VR: generar clips ambisonicos de pocos segundos con fuentes posicionadas y en movimiento para probar mezclas binaurales antes de producir audio definitivo.
- Diseno sonoro para cine inmersivo: crear borradores de escenas FOA a partir de descripciones textuales y luego editarlos para ajustar la posicion de cada fuente (por ejemplo, mover un motor de coche de frente a la derecha).
- Iteracion rapida en estudios de sonido: usar el modo edicion para recolocar una fuente concreta sin regenerar la escena completa, manteniendo el resto de fuentes intactas.
- Investigacion en audio espacial: servir como baseline reproducible (MIT, codigo y paper publicos) para comparar metodos de generacion y edicion ambisonica.
- Generacion de datasets sinteticos: producir pares texto-FOA con ScenePlan asociado para entrenar o evaluar otros modelos de audio espacial.
- Educacion y demostraciones: ilustrar conceptos de Ambisonics y percepcion espacial generando escenas controladas con azimut, elevacion y distancia especificos.
- Previsualizacion en pipelines de postproduccion: integrar la CLI en scripts para generar variantes de una escena con semillas distintas y seleccionar la mejor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere GPU CUDA con soporte de bfloat16; el entorno de referencia es Linux con Python 3.10 o superior.
- VRAM estimada: no disponible de forma explicita; con 399 millones de parametros en el checkpoint principal y componentes adicionales (VAE, encoders), el peso en bfloat16 ronda los 0,8 GB solo para el Transformer, aunque el consumo real depende del VAE y del proceso de difusion.
- GPU recomendadas: no disponible; cualquier GPU CUDA moderna con bfloat16 deberia poder ejecutar la inferencia, aunque no se documentan modelos concretos.
- Cabe en GPU de consumo: probable por tamano de parametros, pero no confirmado en la informacion proporcionada.
- Opciones de despliegue: la CLI oficial (`python -m ambit.infer generate` / `edit`) sobre el repositorio de GitHub; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion texto-a-audio espacial ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Orientado a FOA (tres grados de libertad); no cubre audio de seis grados de libertad ni formatos de orden superior.
- La salida es audio ambisonico de cuatro canales a 44,1 kHz en orden W, Y, Z, X; requiere conversion o renderizado posterior para reproduccion binaural o en altavoces.
- Modelo de investigacion con 0 descargas y 2 likes en el momento de la ficha; no hay evidencia de uso en produccion.
- Riesgo de alucinacion sonora: las fuentes descritas pueden no corresponderse fielmente con el texto, especialmente en escenas con muchas fuentes o instrucciones espaciales complejas.
- Sesgos del dataset de entrenamiento no documentados en la informacion disponible.
- Licencia MIT permite uso comercial, pero los componentes de terceros incluidos (por ejemplo, derivados de stable-audio-tools) conservan sus propias licencias; revisar `LICENSES/` antes de desplegar.
- Requiere GPU CUDA con bfloat16; no se documenta soporte para CPU ni para GPUs sin esa capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/WJM-George/AMBIT
- Codigo e instrucciones: https://github.com/WJM-George/AMBIT
- Demo: https://wjm-george.github.io/AMBIT/
- Paper: https://arxiv.org/abs/2610.34415
- Base de codigo: https://github.com/Stability-AI/stable-audio-tools
