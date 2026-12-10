# tiny-random/unlimited-svg

## Resumen

tiny-random/unlimited-svg es un checkpoint diminuto de inicialización aleatoria derivado de baidu/Unlimited-SVG, un modelo multimodal disenado para convertir imagenes en graficos vectoriales SVG. Lo publica el usuario tiny-random y no constituye un modelo funcional: su proposito es servir como banco de pruebas para depurar la implementacion de la arquitectura, los scripts de carga y los pipelines de inferencia sin necesidad de descargar los 6,67 GB del checkpoint original.

El modelo reproduce la estructura completa del original a escala reducida: un codificador visual DeepEncoder compuesto por un ViT de SAM y un CLIP-L, un proyector lineal y una torre de texto tipo DeepSeek-V2-MoE que actua como decodificador de SVG. Conserva elementos estructurales clave como el enrutamiento MoE con expertos compartidos, la atencion no-MLA y el calendario de atencion global del ViT, pero con anchuras y profundidades minimas.

Es relevante unicamente en el contexto de ingenieria de software: permite validar el codigo de `trust_remote_code`, el flujo `infer` con entradas de 512x512 y la serializacion en BF16 con un fichero de 18 MB. No debe emplearse para generar SVG reales ni para evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal encoder-decoder: DeepEncoder (ViT SAM + CLIP-L + proyector lineal) con decodificador de texto DeepSeek-V2-MoE |
| Parametros totales | 9.022.048 (9,02 M) |
| Parametros activos | MoE con 16 expertos enrutados, top-k 6 y 2 expertos compartidos (no se detalla el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 18,08 MB) |

## Arquitectura y entrenamiento

El modelo replica la topologia de baidu/Unlimited-SVG. La parte visual, denominada DeepEncoder, combina un ViT de SAM con profundidad 6, anchura 32 y bloques de atencion global en las capas 2 y 5, junto con un CLIP-L de profundidad 4, anchura 32 y 4 cabezas. El cuello SAM tiene 8 canales y el downsampling 16 y 32 canales. Un proyector lineal transforma la salida visual de 64 a 32 dimensiones para alimentar la torre de texto.

La torre de texto sigue el diseno DeepSeek-V2-MoE: 4 capas, anchura oculta de 32, 4 cabezas de atencion Q y KV con dimension de cabeza 32, MLP densa de 256 y MLP de experto de 64. Mantiene 16 expertos enrutados con top-k 6 y 2 expertos compartidos, con una capa densa antes del primer bloque MoE. El vocabulario es de 129.280 tokens con embeddings no atados. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO: el checkpoint se inicializa aleatoriamente y no ha sido entrenado. La innovacion estructural es la combinacion de un encoder visual dual (SAM para detalle espacial, CLIP para semantica) con un decodificador MoE eficiente en computo, orientada a la generacion de SVG a partir de imagenes de 512x512.

## Capacidades

- Generacion de texto autoregresiva a partir de embeddings visuales, en la arquitectura de referencia; el checkpoint aleatorio no produce salidas coherentes.
- Entrada imagen-texto con resolucion de 512x512 y prompt textual intercalado con el token de imagen.
- Decodificacion MoE con enrutamiento top-6 sobre 16 expertos y 2 expertos compartidos.
- Soporte de `trust_remote_code` en transformers con `AutoModel` y `AutoTokenizer`.
- Metodo `infer` con parametros `base_size`, `image_size`, `crop_mode` y `eval_mode`.
- No dispone de tool calling, capacidades de agente, modo thinking, audio ni vision adicional mas alla del encoder de imagen.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pruebas de integracion de la arquitectura Unlimited-SVG: permite ejecutar el flujo completo de carga, preprocesado de imagen y llamada a `infer` en segundos y con 18 MB de descarga, validando que el codigo personalizado funciona antes de usar el checkpoint real.
- Depuracion de pipelines de CI: util para tests unitarios que comprueban formas de tensores, nombres de modulos y compatibilidad de versiones de transformers sin coste de GPU significativo.
- Desarrollo de herramientas de conversion de formato: sirve para validar scripts que convierten safetensors a GGUF u otros formatos, verificando la estructura de pesos y el enrutamiento MoE a pequena escala.
- Validacion de serializacion BF16: comprueba que las herramientas de carga respetan el tipo de dato y el layout de los tensores antes de aplicarlas al modelo de 6,67 GB.
- Benchmarking de infraestructura: mide latencia de arranque, uso de memoria y sobrecarga del cargador en entornos de despliegue (vLLM, TGI) con un modelo de juguete.
- Formacion y documentacion: ejemplo didactico para explicar como se compone un modelo multimodal con encoder SAM+CLIP y decodificador MoE sin necesidad de recursos de computo.
- Pruebas de robustez del tokenizador: valida el manejo del vocabulario de 129.280 tokens y de los tokens especiales de imagen y SVG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un checkpoint con inicializacion aleatoria, cualquier metrica de calidad (MMLU, HumanEval, GSM8K, evaluacion de SVG) carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (9,02 M de parametros, aproximadamente 18 MB de pesos) mas el coste de activaciones para entradas de 512x512.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; tambien funciona en CPU para pruebas.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en entornos sin GPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `attn_implementation="eager"`; no se ha verificado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo diminuto, el cuello de botella sera el preprocesado de imagen y la sobrecarga del framework, no la computacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/unlimited-svg | 9,02 M | no disponible | Image-text-to-text (SVG) | no disponible | Hugging Face |
| baidu/Unlimited-SVG | 3,34 B (BF16) | no disponible | Image-text-to-text (SVG) | no disponible | Hugging Face |
| Otros tiny-random de transformers | variable (tipicamente < 10 M) | no disponible | Pruebas de arquitectura | variable | Hugging Face |

La comparacion relevante es con su modelo base: Unlimited-SVG tiene 3,34 B de parametros y 6,67 GB de pesos, mientras que este checkpoint reduce la profundidad y anchura de todas las torres manteniendo la topologia. Frente a otros repositorios `tiny-random`, comparte el mismo proposito de depuracion, pero es especifico para la arquitectura DeepEncoder + DeepSeek-V2-MoE.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: no ha recibido entrenamiento y no genera SVG ni texto con sentido.
- No apto para produccion, investigacion de calidad ni evaluacion de capacidades.
- Sin informacion sobre sesgos, alucinacion o comportamiento multilingue, al no existir entrenamiento.
- Licencia no especificada: no se puede asumir uso comercial sin consultar el repositorio del modelo base.
- El codigo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de usar en entornos sensibles.
- La compatibilidad con ecosistemas de inferencia (vLLM, llama.cpp, TGI) no esta verificada.
- El modelo base declara entradas de 512x512; otras resoluciones pueden requerir ajustes no documentados.
- Generado automaticamente por GPT-6.1-Sol segun la model card; revisar el script `.meta/create_model.py` para conocer el proceso exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tiny-random/unlimited-svg
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Script de creacion: https://huggingface.co/tiny-random/unlimited-svg/blob/main/.meta/create_model.py
- Estructura del modelo: https://huggingface.co/tiny-random/unlimited-svg/blob/main/.meta/model.log
- Entorno de creacion: https://huggingface.co/tiny-random/unlimited-svg/blob/main/.meta/env.json
