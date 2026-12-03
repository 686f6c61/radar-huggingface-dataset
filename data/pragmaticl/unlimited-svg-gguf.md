# Pragmaticl/Unlimited-SVG-GGUF

## Resumen

Unlimited-SVG GGUF es la conversion al formato GGUF del modelo Baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en la generacion de codigo SVG a partir de imagenes. La publica el usuario Pragmaticl (Xylolabs) bajo licencia MIT, manteniendo la autoria original del modelo base de Baidu. El modelo resuelve el problema de la vectorizacion automatica de imagenes raster a graficos vectoriales escalables, una tarea relevante para diseno grafico, documentacion tecnica y pipelines de generacion de assets.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, con cuantizaciones que van desde BF16 (5,88 GB) hasta IQ4_XS (1,64 GB). Incorpora un proyector de vision adaptado a una vista unica de 2048 x 2048 sin tiles, y requiere un parche especifico sobre llama.cpp (commit `ce94c09`) para reconocer el tipo de proyector `unlimitedsvg`.

El modelo base cuenta con aproximadamente 2.934 millones de parametros totales (2,93 mil millones) y esta etiquetado como MoE en los tags del repositorio. El repositorio pesa 18,3 GB e incluye los pesos cuantizados, el proyector multimodal, una importance matrix y el parche de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), etiquetado como MoE en los tags del repo |
| Parametros totales | 2.934.734.080 (2,93 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens (valor usado en los ejemplos de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (texto y proyector multimodal separados; incluye `.imatrix`) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que combina un codificador de vision con un decodificador de texto, disenado para recibir una imagen y emitir codigo SVG. El proyector de vision procesa una unica vista de 2048 x 2048 sin tiles, siguiendo el codigo de inferencia de Baidu, y almacena sus tablas de posicion a ese tamano. Los tags del repositorio indican arquitectura MoE, aunque no se detalla el numero de expertos ni los parametros activos por token.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que los ficheros de texto se cuantizaron con una importance matrix derivada de texto SVG, lo que indica que el ajuste de cuantizacion se optimizo especificamente para la distribucion de tokens de codigo SVG. El modelo base es Baidu/Unlimited-SVG y esta conversion solo transforma los pesos a GGUF y los cuantiza, sin reentrenamiento.

## Capacidades

- Generacion de codigo SVG a partir de imagenes raster (diagramas, graficos, fotos, CAD).
- Conversion de imagen a grafico vectorial escalable, incluyendo reconstruccion de formas y trazados.
- Procesamiento de imagenes de entrada de hasta 2048 x 2048 en una sola vista.
- Salida de SVG valido como XML (verificado en los tests de precision del autor).
- Modo conversacional mediante plantilla de chat `deepseek-ocr` en llama.cpp.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingues no disponibles.

## Casos de uso

- Vectorizacion de logotipos y marcas: el modelo recibe una imagen de logo y genera un SVG editable, util para equipos de diseno que necesitan assets escalables sin redibujar manualmente.
- Conversion de diagramas tecnicos a SVG: a partir de capturas de diagramas de flujo o esquemas, el modelo produce codigo SVG que puede insertarse en documentacion o wikis. La temperatura recomendada de 0 a 0,3 para diagramas favorece la fidelidad.
- Generacion de graficos vectoriales para publicaciones: convertir graficos de barras o lineas rasterizados en SVG para informes y articulos, con temperatura baja para mantener la estructura.
- Digitalizacion de planos y CAD: Baidu sugiere temperaturas de 0 a 0,3 para CAD; el modelo puede transformar bocetos o capturas de planos en SVG vectorial.
- Reconstruccion de ilustraciones y fotos: con temperaturas de 0,5 a 0,8 recomendadas para fotos, el modelo genera SVG que aproximan la imagen original para uso artistico o web.
- Pipeline de generacion de assets en CI/CD: integrable mediante `llama-server` con `--jinja`, permite automatizar la conversion de imagenes a SVG en flujos de build o procesamiento por lotes.
- Prototipado en local sin GPU dedicada: las cuantizaciones Q4_K_M (1,95 GB) e IQ4_XS (1,64 GB) permiten ejecutar el modelo en equipos de consumo con llama.cpp.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL media respecto a BF16 y acuerdo top-1 sobre texto SVG retenido, en fragmentos de 512 tokens) y el numero de SVG validos generados de forma greedy sobre ocho imagenes retenidas.

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| BF16 | 5,88 GB | — | — | 8/8 |
| Q8_0 | 3,13 GB | 0,0025 | 96,9% | 8/8 |
| Q6_K | 2,61 GB | 0,0079 | 93,7% | 8/8 |
| Q5_K_M | 2,22 GB | 0,0194 | 92,3% | 8/8 |
| Q4_K_M | 1,95 GB | 0,0565 | 88,0% | 7/8 |
| IQ4_XS | 1,64 GB | 0,0751 | 86,0% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero de texto mas el proyector multimodal (868 MB en BF16). Con Q5_K_M (2,22 GB) mas proyector, alrededor de 3,1 GB; con IQ4_XS (1,64 GB) mas proyector, alrededor de 2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones bajas; A100 o H100 para BF16 y maximizar velocidad.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, 4060, 4070 o superiores con las cuantizaciones Q4_K_M o IQ4_XS.
- Opciones de despliegue: llama.cpp (obligatorio el commit `ce94c09` con el parche `llama.cpp-unlimited-svg.patch`); `llama-mtmd-cli` para CLI y `llama-server` con `--jinja` para servidor. Otras herramientas (vLLM, TGI, Ollama) no estan soportadas segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG GGUF (este) | 2,93 mil millones | 32.768 | GGUF | MIT | Especializado en imagen a SVG, requiere parche de llama.cpp |
| baidu/Unlimited-SVG (base) | 2,93 mil millones | no disponible | safetensors | MIT | Modelo original, requiere codigo de inferencia de Baidu |
| Alternativas especializadas en imagen a SVG | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion facilitada.

## Limitaciones y advertencias

- Requiere un parche especifico sobre llama.cpp (commit `ce94c09`); versiones sin parche rechazan el proyector con el error `unknown projector type: unlimitedsvg`.
- La imagen debe preprocesarse manualmente: rellenar a 2048 x 2048 sobre fondo gris y aplanar la transparencia sobre blanco; de lo contrario, la calidad puede degradarse.
- El prompt debe ser exactamente ` SVG:` con espacio inicial cuando se usa `llama-mtmd-cli`, ya que la herramienta coloca la imagen primero.
- Con `llama-server` es necesario arrancar con `--jinja` y sin `--chat-template`, enviando imagen y texto en un unico mensaje de usuario.
- En Q4_K_M solo 7 de 8 imagenes produjeron SVG valido en las pruebas del autor; IQ4_XS mantiene 8/8 pero con mayor divergencia KL (0,0751).
- No se documentan sesgos conocidos ni evaluaciones de alucinacion; al ser un modelo de generacion de codigo SVG, puede producir trazados inexactos o SVG sintacticamente validos pero visualmente incorrectos.
- Idiomas soportados no disponibles; la model card no especifica cobertura multilingue.
- La licencia MIT permite uso comercial, pero el modelo base es de Baidu y se recomienda revisar los terminos del modelo original.
- El repositorio figura con 0 likes y 766 descargas en el momento de la consulta, lo que indica adopcion temprana y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pragmaticl/Unlimited-SVG-GGUF
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit requerido de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/ce94c097bc2e6d8023728ce9f85de8247264d8b7
- Licencia (copia en repo): https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/blob/main/LICENSE
- Grafico KL por tamano: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/mean-kl-by-size-dark.png
- Grafico top-1 por tamano: https://huggingface.co/Xylolabs/Unlimited-SVG-GGUF/resolve/main/top1-by-size-dark.png
