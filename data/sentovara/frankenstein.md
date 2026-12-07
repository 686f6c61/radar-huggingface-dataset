# Sentovara/Frankenstein

## Resumen

Frankenstein es un modelo de lenguaje experimental construido por Sentovara (proyecto liderado por Jonathan Harriss) mediante una variante extrema de model stitching: ensambla bloques de capas procedentes de diez familias de modelos abiertos distintos, conectados por nueve "junts" (una matriz y un offset cada uno) calculados en un unico paso de forma cerrada. No se ejecuto ningun paso de entrenamiento ni se modifico ningun peso donante. El objetivo no es superar a los modelos donantes, sino demostrar que es posible hacer fluir informacion a traves de representaciones internas incompatibles sin entrenamiento.

El modelo ocupa 15,8 GB en disco y combina aproximadamente 7600 millones de parametros donantes mas los nueve junts. La primera capa (lectura del texto) proviene de ibm-granite/granite-3.0-8b-base y la ultima (escritura de la respuesta) de Qwen/Qwen2.5-7B; entre medias se intercalan bloques de Falcon-7B, Pythia-6.9B, OLMo-2-7B, Mistral-7B-v0.3, RedPajama-INCITE-7B, Amber y OpenLLaMA-7B.

Es relevante como prueba de concepto de interoperabilidad entre arquitecturas y como material de investigacion sobre representaciones internas y alineacion de espacios latentes, no como modelo listo para produccion: rinde por debajo de cada uno de sus donantes y carece de instruction tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ensamblado por stitching de capas de 10 familias distintas (no es un transformer homogeneo) |
| Parametros totales | ~7,6 mil millones de parametros donantes + 9 junts (matriz + offset cada uno) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; los junts se calcularon con frases de hasta 64 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (cada bloque donante conserva su licencia Apache 2.0 original; ver LICENSE y NOTICE) |
| Formato de pesos | safetensors (carga mediante loader propio, no compatible con AutoModel) |

## Arquitectura y entrenamiento

Frankenstein no es un transformer convencional: es un ensamblaje de bloques de capas extraidos de diez modelos distintos. El bloque 1 (capas 0-9 de 40 de Granite-3.0-8B) procesa el texto de entrada; los bloques 2 a 9 toman dos capas cada uno de Falcon-7B, Pythia-6.9B, OLMo-2-7B, Mistral-7B-v0.3, RedPajama-INCITE-7B, Amber, OpenLLaMA-7B y Yi-6B; el bloque 10 (capas 21-27 de 28 de Qwen2.5-7B) genera la respuesta. Entre bloques se insertan nueve junts, cada uno compuesto por una matriz y un offset.

La innovacion tecnica es el calculo de los junts en un unico paso de forma cerrada, sin retropropagacion ni ajuste fino: se estima la transformacion lineal (mas offset) que alinea el espacio de activaciones de la salida de un bloque con la entrada del siguiente, a partir de pares de activaciones sobre frases de hasta 64 tokens. No hubo RLHF, DPO ni instruction tuning de ningun tipo. El texto entra por el tokenizador del primer donante y sale por el vocabulario del ultimo, lo que implica una traduccion implicita de vocabularios en los extremos.

## Capacidades

- Generacion de texto fluido en ingles.
- Retencion de hechos simples y de conocimiento factual basico ("The capital of France is" devuelve "Paris"; "Water is made of hydrogen and" devuelve "oxygen").
- Razonamiento aritmetico debil (limitacion declarada por el autor).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo thinking.
- Multilingue: solo ingles.
- Sin instruction tuning: no sigue instrucciones de forma fiable.

## Casos de uso

- Investigacion sobre model stitching: permite estudiar como se alinean espacios latentes entre familias de modelos distintas sin coste de entrenamiento, usando los nueve junts como objeto de analisis.
- Docencia y divulgacion: ejemplo reproducible de que la informacion puede atravesar representaciones internas heterogeneas, util en cursos de interpretabilidad y arquitecturas de LLM.
- Experimentos de interoperabilidad de tokenizadores: el flujo de tokenizador del primer donante al vocabulario del ultimo sirve para estudiar traduccion entre vocabularios en el espacio de activaciones.
- Pruebas de control y metodologia: el modelo incluye un control sin informacion (24,4% en ARC-Easy frente al 25% de azar) que sirve como referencia para validar disenos experimentales de stitching.
- Reproduccion de resultados: el repositorio y el loader propio permiten replicar las cifras publicadas (ARC-Easy, PIQA y una comprobacion de proyecto de 600 preguntas) y auditar el metodo.
- Generacion de texto exploratoria en entornos de investigacion: aceptable para frases cortas y hechos simples en ingles, siempre que no se requiera precision ni instrucciones.

## Benchmarks y rendimiento

| Test | Frankenstein | Control sin informacion | Azar | Donantes por separado |
|---|---|---|---|---|
| ARC-Easy (500 preguntas) | 47,8% | 24,4% | 25% | 65,4% - 80,8% |
| PIQA (500 preguntas) | 63,2% | 52,0% | 50% | 73,6% - 80,0% |
| Comprobacion de proyecto (600 preguntas) | 75,7% | 60,7% | 50% | 77,5% - 94,7% |

El propio autor senala que el modelo puntua por debajo de cada uno de sus donantes: es una demostracion de que el metodo funciona, no un modelo mas capaz. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB en el formato publicado (15,8 GB de pesos en safetensors mas overhead de activaciones y del loader).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o cualquier GPU con 24 GB o mas; una RTX 4090 (24 GB) es el minimo practico en consumer.
- No cabe en GPUs consumer de 8-16 GB en el formato actual; no se documentan cuantizaciones que lo reduzcan.
- Despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama, ya que no carga con AutoModel y requiere el loader propio del repositorio (`frankenstein.load`). Dependencias: torch, transformers y safetensors.
- Latencia y throughput: el autor indica que la generacion es lenta porque el texto se relee a traves de los diez bloques para cada token nuevo; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frankenstein | ~7,6 B donantes + 9 junts | no disponible (junts calculados a 64 tokens) | Stitching de 10 familias sin entrenamiento | Apache 2.0 | Hugging Face, loader propio |
| Qwen2.5-7B (donante) | 7,6 B | 32 K (segun model card del donante) | Transformer denso entrenado | Apache 2.0 | Hugging Face, ecosistema estandar |
| Mistral-7B-v0.3 (donante) | 7,2 B | 32 K (segun model card del donante) | Transformer denso entrenado | Apache 2.0 | Hugging Face, ecosistema estandar |
| Yi-6B (donante) | 6 B | 4 K (segun model card del donante) | Transformer denso entrenado | Apache 2.0 | Hugging Face, ecosistema estandar |

La comparativa relevante es contra sus propios donantes: cada uno supera a Frankenstein en ARC-Easy, PIQA y la comprobacion de proyecto, y todos cargan con herramientas estandar. Frankenstein solo es comparable en el eje metodologico, no en rendimiento.

## Limitaciones y advertencias

- Rendimiento inferior a todos sus donantes en los tres tests publicados.
- Razonamiento aritmetico debil y tendencia a repetirse, segun el autor.
- Sin instruction tuning: no responde de forma fiable a instrucciones.
- Los junts se calcularon con frases de hasta 64 tokens; no hay garantia de comportamiento correcto con entradas mas largas.
- Solo ingles.
- Generacion lenta por relectura completa del texto a traves de los diez bloques en cada token.
- No es compatible con AutoModel ni con los runners habituales (vLLM, TGI, llama.cpp, Ollama); requiere el loader del repositorio.
- Riesgo de alucinacion alto y sin mitigaciones documentadas (no hay RLHF ni filtros).
- Sesgos: no documentados por el autor; al heredar bloques de diez modelos distintos, los sesgos de cada donante pueden propagarse de forma no controlada.
- Licencia Apache 2.0, pero cada bloque conserva la licencia de su donante; es obligatorio revisar LICENSE y NOTICE antes de cualquier uso, incluido el comercial.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Frankenstein
- Donante 1: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Donante 2: https://huggingface.co/tiiuae/falcon-7b
- Donante 3: https://huggingface.co/EleutherAI/pythia-6.9b
- Donante 4: https://huggingface.co/allenai/OLMo-2-1124-7B
- Donante 5: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Donante 6: https://huggingface.co/togethercomputer/RedPajama-INCITE-7B-Base
- Donante 7: https://huggingface.co/LLM360/Amber
- Donante 8: https://huggingface.co/openlm-research/open_llama_7b
- Donante 9: https://huggingface.co/01-ai/Yi-6B
- Donante 10: https://huggingface.co/Qwen/Qwen2.5-7B
- Write-up del metodo: anunciado como "en preparacion" en la model card, sin enlace publicado
