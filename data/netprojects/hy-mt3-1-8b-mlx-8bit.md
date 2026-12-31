# netprojects/Hy-MT3-1.8B-MLX-8bit

## Resumen

Hy-MT3-1.8B-MLX-8bit es la conversion a MLX, cuantizada a 8 bits, del modelo de traduccion multilingue tencent/Hy-MT3-1.8B, realizada por NetProjects para su ejecucion en Apple Silicon. Se trata de la variante mas pequena de la familia Hy-MT3 de Tencent (publicada el 24 de noviembre de 2026 junto a las versiones 7B y 30B-A3B), disenada para traduccion entre aproximadamente 100 idiomas y dialectos, incluyendo las 33 lenguas de Hy-MT2, cinco lenguas y dialectos minoritarios chinos y 64 idiomas nuevos como griego, rumano, hungaro y las lenguas nordicas y balticas.

El modelo base es un transformer denso de 1.8B parametros y 32 capas, orientado a portatiles y tareas rapidas de traduccion. Segun Tencent, frente a Hy-MT2 reduce un 43% los errores de traduccion, un 74% las omisiones o adiciones y un 40% los errores de seguimiento de instrucciones, y afirma que incluso la version de 1.8B supera a servicios comerciales como Microsoft Translator y Qwen-MT-Flash en traduccion general.

Esta build concreta ocupa 1.9 GB en el repositorio y, segun las comprobaciones del autor de la conversion, mantiene el 100.0% de acuerdo en el siguiente token frente al modelo bf16 y supera 10/10 pruebas de humo de traduccion, lo que la convierte en una opcion practica para inferencia local en Mac con 8 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura hunyuan_v1_dense, 32 capas) |
| Parametros totales | 1.8B (denominacion del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entradas de hasta ~8K tokens; hasta 4.096 tokens nuevos generados (recomendacion de Tencent) |
| Tipos de cuantizacion | 8-bit affine, group size 64 (existe tambien una build de 4 bits, 1.0 GB) |
| Idiomas soportados | ~100 idiomas y dialectos (33 de Hy-MT2, 5 lenguas/dialectos minoritarios chinos, 64 nuevos); lista exacta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 32 capas con 1.8B parametros, identificado en los metadatos como arquitectura hunyuan_v1_dense. La build de este repositorio no reentrena el modelo: convierte a MLX la revision `57bf8ed` de tencent/Hy-MT3-1.8B con mlx-lm y aplica cuantizacion affine de 8 bits con grupo de 64, lo que reduce el peso a 1.9 GB.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del entrenamiento. La model card si documenta el proceso de conversion y verificacion: comprobacion de hashes SHA-256 de todos los ficheros del revision fijado, comparacion token a token contra el modelo bf16 (100.0% de coincidencia en el siguiente token mas probable sobre 211 posiciones) y prueba de humo de traduccion con 10 prompts en griego, chino, japones, aleman, frances, espanol, arabe y ruso, con resultado 10/10. Las pruebas se realizaron en un MacBook Pro M5 Max de 128 GB con mlx-lm 0.32.2.

## Capacidades

- Traduccion multilingue entre aproximadamente 100 idiomas y dialectos, incluyendo griego, rumano, hungaro, lenguas nordicas y balticas, y cinco lenguas y dialectos minoritarios chinos.
- Traduccion con listas de terminologia mediante plantillas de prompt del tipo "`termino` se traduce como `traduccion`".
- Control de estilo y preferencias personales a traves de instrucciones en el prompt.
- Traduccion que preserva delimitadores y datos estructurados (JSON, XML).
- Seguimiento de instrucciones de formato: el modelo puede limitarse a emitir solo la traduccion sin explicaciones adicionales.
- Generacion de texto autoregresiva generica, al ser un modelo de lenguaje causal.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion local en portatiles Mac: con 1.9 GB de pesos y un requisito sugerido de 8 GB de memoria unificada, el modelo permite traducir documentos y textos sin conexion en un MacBook de gama basica con MLX, sin depender de APIs externas.
- Traduccion de documentacion tecnica con terminologia controlada: las plantillas de listas de terminologia del modelo permiten fijar equivalencias exactas de terminos especializados, lo que es adecuado para guias de producto, manuales y documentacion de software.
- Traduccion de ficheros JSON y XML: el soporte documentado para preservar delimitadores y datos estructurados permite traducir ficheros de recursos de localizacion (i18n) manteniendo claves y etiquetas intactas.
- Atencion al cliente multilingue: el modelo traduce respuestas de soporte entre cerca de 100 idiomas con prompts de hasta ~8K tokens, adecuado para sistemas de mensajeria que requieren traduccion de baja latencia en local.
- Integracion en servidores compatibles con OpenAI: mediante `mlx_lm.server` se expone una API HTTP local que puede conectarse a herramientas existentes que consuman la interfaz OpenAI, sin salida a Internet.
- Traduccion de contenidos editoriales y correos: con temperatura 0.7, top_p 0.6 y top_k 20 (ajustes recomendados por Tencent), el modelo es util para traducir correos, articulos breves y notas internas en entornos donde la confidencialidad impide usar servicios en la nube.
- Prototipado de pipelines de traduccion: al ser una build MLX ligera y verificada contra bf16 (100.0% de coincidencia en el siguiente token), sirve para validar prompts y plantillas antes de desplegar las variantes 7B o 30B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita mejoras reportadas por Tencent frente a Hy-MT2 (43% menos errores de traduccion, 74% menos omisiones o adiciones, 40% menos errores de seguimiento de instrucciones) y la afirmacion de que el modelo de 1.8B supera a Microsoft Translator y Qwen-MT-Flash en traduccion general, pero remite al informe tecnico (arXiv 2611.27673) para los resultados completos, que no se incluyen en la informacion proporcionada.

| Prueba de conversion | Resultado |
|---|---|
| Acuerdo de siguiente token con bf16 | 100.0% (8-bit, 211 posiciones) |
| Prueba de humo de traduccion | 10/10 prompts correctos |
| Hash SHA-256 de ficheros fuente | Todos coinciden con la revision fijada |

## Requisitos de hardware

- Memoria unificada recomendada: 8 GB o mas en Mac (la build de 8 bits ocupa 1.9 GB y el autor sugiere ese minimo para dejar margen a macOS y prompts largos; documentos largos requieren mas memoria).
- GPU: disenado para Apple Silicon mediante MLX; no se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en cualquier Mac con Apple Silicon de 8 GB en adelante; para 8 GB existe tambien la build de 4 bits (1.0 GB) y para 16 GB se sugiere el 7B en 6 u 8 bits.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python `mlx_lm.load`/`generate`) y servidor compatible con OpenAI mediante `mlx_lm.server`. Requiere mlx-lm >= 0.32.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-MLX-8bit (este) | 1.8B denso | ~8K entrada / 4.096 salida | MLX safetensors 8-bit, 1.9 GB | Apache-2.0 | 100.0% acuerdo con bf16; 8 GB+ de RAM en Mac |
| netprojects/Hy-MT3-1.8B-MLX-4bit | 1.8B denso | ~8K entrada / 4.096 salida | MLX 4-bit, 1.0 GB | Apache-2.0 | 93.4% acuerdo con bf16; misma prueba de humo 10/10 |
| netprojects/Hy-MT3-7B-MLX-8bit | 7B denso | ~8K entrada (segun card base) | MLX 8-bit, 8.0 GB | Apache-2.0 | Pensado para Mac de 16 GB |
| netprojects/Hy-MT3-30B-A3B-MLX-6bit | 30B-A3B (MoE) | no disponible | MLX 6-bit, 24.4 GB | Apache-2.0 | Recomendado para Mac de 48 GB |

## Limitaciones y advertencias

- Esta build solo funciona en Apple Silicon con MLX; no es directamente ejecutable con vLLM, llama.cpp, Ollama ni TGI.
- El modelo esta especializado en traduccion: no se documentan capacidades de razonamiento general, codigo, matematicas, tool calling ni agentes.
- El contexto de entrada recomendado es de aproximadamente 8K tokens; los documentos largos deben trocearse y requieren mas memoria de la sugerida.
- Riesgo de alucinacion y de omisiones o adiciones presente en cualquier modelo de traduccion neuronal; no hay evaluacion independiente publicada en la informacion disponible.
- No se dispone de la lista exacta de idiomas soportados ni de datos sobre sesgos por idioma o dominio.
- La model card advierte de que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos.
- La build cuantizada a 8 bits mantiene el 100.0% de acuerdo con bf16 en la prueba realizada, pero esta se limita a 211 posiciones y 10 prompts; el comportamiento en dominios no probados puede diferir.
- NetProjects no esta afiliado a Tencent; la licencia Apache-2.0 se hereda del modelo base y el fichero LICENSE.txt es el original de Tencent, con un NOTICE que describe la conversion. Se recomienda citar el trabajo de Tencent.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit
- Build 7B 4-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-4bit
- Build 7B 6-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-6bit
- Build 7B 8-bit: https://huggingface.co/netprojects/Hy-MT3-7B-MLX-8bit
- Build 30B-A3B LayerFit 4-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build 30B-A3B 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 30B-A3B 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Perfil del autor de las conversiones: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
- Informe tecnico de Tencent: arXiv 2611.27673 (referenciado en la model card)
