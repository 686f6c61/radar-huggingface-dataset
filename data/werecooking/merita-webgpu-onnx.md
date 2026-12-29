# WeReCooking/MeRiTA-WebGPU-ONNX

## Resumen

MeRiTA-WebGPU-ONNX es un paquete de pesos en formato ONNX publicado por WeReCooking para ejecutar en el navegador el modelo SAM 3D Body (con backbone DINOv3 ViT-H+) de Meta, tal como se usa en el flujo de trabajo ComfyUI-MeRiTA. El repositorio incluye el grafo de segmentacion de partes del cuerpo y manos, los decodificadores de rig corporal y de fusion, y las utilidades de preparacion de recortes (caja, crop y handcrop), todo exportado a ONNX para su ejecucion con ONNX Runtime Web sobre WebGPU.

El modelo resuelve la reconstruccion de la superficie corporal 3D y el rig de una persona a partir de una o varias imagenes o fotogramas de video, procesando recortes de 512 x 512. Su relevancia actual radica en que traslada una pipeline nativa de Python/ComfyUI a un entorno web sin servidor, con cuantizacion INT8 en el backbone y verificacion numerica frente a la implementacion de referencia.

El repositorio ocupa 2,0 GB y se distribuye bajo la SAM License de Meta. No es un modelo de texto: no dispone de ventana de contexto, vocabulario ni capacidades linguisticas, por lo que los campos de esta ficha referidos a generacion de lenguaje se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer: SAM 3D Body con backbone DINOv3 ViT-H+ y decodificadores especificos (body, hand, merge) |
| Parametros totales | No disponible (el autor indica que el backbone tiene pesos de 8 bits y el repo pesa 2,0 GB; no se desglosa el numero de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada por recortes de 512 x 512 y minimo de 2 fotogramas |
| Tipos de cuantizacion | INT8 (8 bits) en el backbone; decodificadores en coma flotante, decodificados desde los pesos INT8 de Comfy-Org/sam-3d-body |
| Idiomas soportados | No disponible (modelo de vision, sin interfaz linguistica) |
| Licencia | SAM License (licencia "other" de Meta) |
| Formato de pesos | ONNX (ficheros .onnx con pesos externos .bin: backbone.onnx/.bin y decoder.bin) |

## Arquitectura y entrenamiento

La pipeline se compone de grafo ONNX independientes que deben ejecutarse en este orden: `meta` (caja a recorte) -> `crop` -> `backbone` -> `body` -> `handcrop` -> `backbone` -> `hand` -> `merge`. El backbone extrae caracteristicas de imagen con DINOv3 ViT-H+, los decodificadores `body.onnx` y `hand.onnx` producen la superficie y el rig de cuerpo y manos, y `merge.onnx` fusiona ambas salidas. Los grafos `meta.onnx`, `crop.onnx` y `handcrop.onnx` preparan los recortes de 512 x 512 a partir de la imagen de entrada.

El autor no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, etapas de ajuste). Se indica que los grafos ejecutan codigo propio de ComfyUI partiendo de los pesos publicados en Comfy-Org/sam-3d-body en INT8, decodificados a coma flotante y con el backbone re-cuantizado a 8 bits. Las comprobaciones recogidas en la model card, sobre dos fotogramas de video, reportan una diferencia mediana de 0,6 mm en la superficie corporal (peor caso 3,9 mm) frente al flujo de ComfyUI en INT8; ONNX Runtime Web en CPU frente a ONNX Runtime nativo arroja menos de 0,001 mm, y los decodificadores en WebGPU (GPU por software) frente a nativo, 0,05 mm en el peor caso.

## Capacidades

- Reconstruccion de superficie corporal 3D y generacion de rig corporal a partir de imagenes o fotogramas de video.
- Estimacion independiente y fusion de la geometria de las manos (`hand` y `merge`).
- Preparacion automatica de recortes: localizacion de la caja del sujeto (`meta`), recorte principal (`crop`) y recorte de manos (`handcrop`) a 512 x 512.
- Procesamiento de secuencias de video con un minimo de 2 fotogramas; una imagen unica debe duplicarse.
- Ejecucion en navegador mediante ONNX Runtime Web con aceleracion WebGPU.
- No dispone de generacion de texto, razonamiento simbolico, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Extension de navegador para probar ajuste de ropa virtual: el flujo ONNX completo se ejecuta en cliente con WebGPU, de modo que la imagen del usuario no abandona el dispositivo y no requiere backend de inferencia.
- Demo interactiva sin servidor de reconstruccion corporal 3D: permite validar la calidad de la superficie y del rig antes de integrar el proceso en una aplicacion web o en ComfyUI.
- Explicacion tecnica en ComfyUI-MeRiTA desde el navegador: los grafos reproducen los pesos de Comfy-Org/sam-3d-body, por lo que sirven para comparar resultados frente al flujo nativo con las tolerancias medidas (0,6 mm mediana).
- Aceleracion de la etapa de deteccion en aplicaciones de captura por webcam: `meta` y `crop` a 512 x 512 generan los recortes que despues consumen los decodificadores, con un coste reducido respecto al backbone.
- Investigacion reproducible en entornos sin GPU de servidor: ONNX Runtime Web permite ejecutar la pipeline en CPU o en GPU por software y contrastar numeros frente a la implementacion nativa (diferencias de 0,05 mm o menos).
- Integracion en visores 3D o motores de juego basados en web: el rig de cuerpo y la fusion de manos se realizan en `merge.onnx` y pueden conectarse a un esqueleto animable en el propio cliente.

## Benchmarks y rendimiento

La model card no publica metricas de benchmarks estandar (MMLU, HumanEval, GSM8K u otros), por lo que se recogen unicamente las comprobaciones de equivalencia numerica del autor.

| Comparacion | Diferencia en superficie corporal |
|---|---|
| Estos ficheros frente a ComfyUI (INT8) | Mediana 0,6 mm; peor caso 3,9 mm |
| ONNX Runtime Web en CPU frente a ONNX Runtime nativo | Menos de 0,001 mm |
| Decodificadores en WebGPU (GPU por software) frente a nativo | Peor caso 0,05 mm |

Los datos proceden de dos fotogramas de video. El autor advierte de que el backbone no se ha ejecutado todavia en una GPU real.

## Requisitos de hardware

- VRAM: no disponible como cifra medida; el repo ocupa 2,0 GB en disco y el backbone se cuantiza a 8 bits, si bien la card no publica pico de memoria durante la inferencia.
- GPU: no hay requisitos validados por el autor; el backbone no se ha probado en una GPU real y WebGPU se ejecuto sobre una GPU por software.
- GPU de consumo: no disponible; no se confirma el comportamiento en RTX 4090, RTX 5090 u otras tarjetas domesticas.
- Despliegue: ONNX Runtime Web con backend WebGPU (tambien CPU) en navegador; en servidor, los mismos grafos pueden ejecutarse con ONNX Runtime nativo, COMUN: no se mencionan vLLM, TGI, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la card solo muestra la equivalencia numerica frente a la implementacion nativa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros y contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MeRiTA-WebGPU-ONNX (WeReCooking) | SAM 3D Body + DINOv3 ViT-H+ en ONNX Web | No disponible (2,0 GB); sin contexto | SAM License | ONNX (+ .bin) | HF: WeReCooking/MeRiTA-WebGPU-ONNX |
| Comfy-Org/sam-3d-body | Modelo base en INT8 para ComfyUI | No disponible | SAM License (según la del modelo de Meta) | Pesos para ComfyUI | HF: Comfy-Org/sam-3d-body |
| facebook/sam-3d-body-dinov3 | Modelo base de Meta | No disponible; sin contexto | SAM License | Classficacion en la card original: no disponible | HF: facebook/sam-3d-body-dinov3 |
| ComfyUI-MeRiTA | Nodo y flujo de trabajo, no modelo | N/A | N/A siguiendo la licencia del modelo | Codigo y nodos | GitHub: Burgstall-labs/ComfyUI-MeRiTA |

La comparativa arroja como equivalente más directo el propio flujo nativo de ComfyUI; las alternativas no se han evaluado aquí.

## Limitaciones y advertencias

- La SAM License limita el uso comercial y las redistribuciones; conviene revisar las condiciones de Meta antes de integrar el modelo en producto.
- El backbone no se ha ejecutado en una GPU real; el rendimiento y la estabilidad en WebGPU hardware dedicado no estan verificados.
- Requiere al menos 2 fotogramas; las imagenes unicas deben duplicarse manualmente.
- Las salidas se validan en 2 fotogramas de video; las diferencias reportadas (hasta 3,9 mm en superficie frente a ComfyUI) pueden no ser representativas en otras escenas.
- Los recortes fijos de 512 x 512 condicionan la precision en objetos pequeños o muy ocluidos, aunque el proceso incorpora `handcrop`.
- Modelo de vision sin soporte de texto ni idiomas; no hay interfaz conversacional ni forma de preguntar en lenguaje natural.
- No se publican datos sobre sesgos (color de piel, genero, vestimenta), falsos positivos o robustez ante dominios fuera de distribucion.
- Se trata de un paquete de pesos de autor independiente (WeReCooking) con 0 descargas; su fiabilidad como modulo de produccion esta respaldada solo por la card y las pruebas del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WeReCooking/MeRiTA-WebGPU-ONNX
- Modelo base: https://huggingface.co/facebook/sam-3d-body-dinov3
- Pesos intermedios INT8: https://huggingface.co/Comfy-Org/sam-3d-body
- Flujo original (ComfyUI): https://github.com/Burgstall-labs/ComfyUI-MeRiTA
