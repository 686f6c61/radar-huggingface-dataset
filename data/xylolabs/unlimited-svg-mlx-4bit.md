# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo baidu/Unlimited-SVG de Baidu: un modelo multimodal de tipo image-text-to-text que recibe una imagen y genera un grafico vectorial SVG como salida. La ficha corresponde al repositorio Xylolabs/Unlimited-SVG-MLX-4bit, publicado por Xylolabs, que redistribuye los pesos convertidos para ejecucion en Apple Silicon mediante la libreria MLX y mlx-vlm.

El modelo base es un transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio, con un codificador de vision y un proyector que alimentan al modelo de lenguaje. La cuantizacion es mixta: 4 bits afines (grupo 64) en los expertos enrutados, 8 bits afines (grupo 64) en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y bfloat16 en el codificador de vision, el proyector, el router de expertos y las normas.

Su relevancia practica es que reduce el repositorio a 2,7 GB, frente a los 6,67 GB de la version BF16, manteniendo una fidelidad alta respecto al modelo sin cuantizar (KL medio de 0,0302 y 92,8 % de coincidencia top-1 en el conjunto de evaluacion del autor). Permite convertir imagenes en SVG en equipos con memoria unificada moderada, sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), codificador de vision y proyector |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la decodificacion se limita a 30.000 tokens en el script de referencia) |
| Tipos de cuantizacion | 4 bits afines (grupo 64) en expertos enrutados; 8 bits afines (grupo 64) en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; bfloat16 en codificador de vision, proyector, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, de Baidu, y este repositorio es una conversion cuantizada del mismo. La arquitectura combina un codificador de vision con un modelo de lenguaje de tipo MoE: el router de expertos y las normas se mantienen en bfloat16, los expertos enrutados se cuantizan a 4 bits y el resto de componentes del lenguaje a 8 bits. El codificador de vision y el proyector se ejecutan en float32 durante la inferencia segun el script incluido.

El preprocesado del script de referencia aplana la transparencia sobre blanco, aplica la orientacion EXIF, rellena la imagen hasta una unica vista de 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicubico y sin teselas, y usa el prompt `<image> SVG:`. La decodificacion es voraz con un maximo de 30.000 tokens. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de SVG a partir de imagenes: entrada de imagen y salida de codigo vectorial SVG.
- Procesamiento de imagen con soporte de transparencia (aplanada sobre blanco), orientacion EXIF y relleno a 2048 x 2048.
- Generacion de codigo estructurado de hasta 30.000 tokens en la configuracion de referencia.
- Modo conversacional y entrada image-text-to-text, segun el pipeline declarado.
- Control de temperatura recomendado por Baidu: 0 a 0,3 para diagramas, graficos y CAD; 0,5 a 0,8 para fotografias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: solo vision (imagen a texto/SVG); audio no disponible.

## Casos de uso

- Vectorizacion de logotipos e iconos: el modelo convierte una imagen raster de un icono o logotipo en un SVG editable, util para regenerar activos de marca sin redibujado manual.
- Digitalizacion de diagramas y esquemas tecnicos: con temperatura baja (0 a 0,3), puede transformar capturas de diagramas de bloques o esquemas electricos en SVG escalable para documentacion tecnica.
- Conversion de graficos y figuras de informes: permite pasar figuras raster de articulos o informes a SVG para reutilizarlas en publicaciones con calidad vectorial.
- Limpieza de planos CAD y croquis: con temperatura en el rango 0 a 0,3, es adecuado para reconstruir croquis y planos sencillos como trazados vectoriales.
- Vectorizacion de fotografias con estilo artistico: con temperatura de 0,5 a 0,8, genera interpretaciones vectoriales de fotografias, util para ilustraciones o fondos.
- Integracion en flujos de diseno en macOS: al ejecutarse con mlx-vlm sobre Apple Silicon, puede incorporarse a scripts locales que procesen lotes de imagenes y generen SVG sin depender de servicios en la nube.
- Prototipado de interfaces y wireframes: a partir de capturas de pantalla se pueden obtener SVG de baja fidelidad para maquetas o documentacion de producto.

## Benchmarks y rendimiento

Datos publicados por el autor del repositorio (divergencia KL media respecto a MLX BF16 y coincidencia top-1 sobre los SVG de ocho imagenes reservadas, 9.066 tokens, con la imagen en contexto; el SVG de la fotografia se corta en sus primeros 4.000 tokens; la columna Valid SVG cuenta salidas voraces que cierran y se parsean como XML):

| Cuantizacion | Tamano | KL | Top-1 | Valid SVG |
|---|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,71 GB | 0,0302 | 92,8 % | 8/8 |
| Xylolabs MLX 5-bit | 3,013554857 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX 8-bit | 3,921883941 GB | 0,005305 | 96,29 % | 8/8 |
| Xylolabs MLX BF16 | 6,67 GB | no disponible | no disponible | 7/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,7 GB en disco; la inferencia en MLX requiere cargar los pesos cuantizados mas las activaciones del codificador de vision en float32 y una ventana de generacion de hasta 30.000 tokens, por lo que conviene disponer de al menos 6-8 GB de memoria unificada.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (series M1, M2, M3 y M4).
- Compatibilidad con GPU consumer NVIDIA: no disponible; los pesos MLX no estan pensados para CUDA y requeririan otra conversion.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script unlimited_svg_mlx.py incluido en el repositorio; vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-4bit | 2,71 GB | no disponible | KL 0,0302; top-1 92,8 %; 8/8 SVG validos | MIT | MLX (Apple Silicon) |
| Xylolabs/Unlimited-SVG-MLX-8bit | 3,921883941 GB | no disponible | KL 0,005305; top-1 96,29 %; 8/8 SVG validos | MIT | MLX (Apple Silicon) |
| Xylolabs/Unlimited-SVG-MLX-bf16 | 6,67 GB | no disponible | 7/8 SVG validos | MIT | MLX (Apple Silicon) |
| baidu/Unlimited-SVG | no disponible | no disponible | no disponible | MIT | Modelo base original |

No se dispone de datos sobre otros modelos comparables de vectorizacion imagen-a-SVG en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia medible frente al modelo BF16 (KL 0,0302, top-1 92,8 %), mayor que en las variantes de 5 y 8 bits.
- El conjunto de evaluacion es muy pequeno (ocho imagenes, 9.066 tokens), por lo que las cifras de fidelidad no son concluyentes para produccion.
- La salida puede no ser un SVG valido: en la version BF16 se obtuvieron 7/8 SVG validos, lo que indica que la generacion voraz puede producir XML mal formado o no cerrado.
- La decodificacion de referencia esta limitada a 30.000 tokens; imagenes complejas o fotografias pueden truncarse (en la evaluacion, el SVG de la fotografia se corta en 4.000 tokens).
- El preprocesado de referencia rellena a 2048 x 2048 sin teselas y aplana la transparencia, lo que puede perder detalle en imagenes de relacion de aspecto extrema o con fondos transparentes.
- Los pesos estan en formato MLX y requieren Apple Silicon y mlx-vlm 0.8.1; no son directamente utilizables en CUDA ni en otros entornos.
- No hay informacion sobre sesgos, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia MIT permite uso comercial, pero los cambios respecto al modelo base deben consultarse en el archivo NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante 8 bits: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante 5 bits: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Variante BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Comparativa completa: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
