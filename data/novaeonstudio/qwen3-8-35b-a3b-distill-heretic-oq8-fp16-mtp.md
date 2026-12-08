# NovaeonStudio/Qwen3.8-35B-A3B-Distill-Heretic-oQ8-fp16-mtp

## Resumen

Qwen3.8-35B-A3B-Distill-Heretic-oQ8-fp16-mtp es una variante ajustada en comportamiento del modelo empero-ai/Qwen3.8-35B-A3B-Distill, publicada por Novaeon.Studio. Se trata de un modelo de mezcla de expertos (MoE) de la familia Qwen3.5/3.6 con 35.951.822.704 parametros totales y aproximadamente 3.000 millones activos por token, que combina un encoder de vision con un transformer hibrido GatedDeltaNet mas atencion completa. La compilacion aplica una edicion direccional de pesos post-entrenamiento (LoRA de rango 50 fusionado en el checkpoint original) y una cuantizacion oQ8 de oMLX, manteniendo intactos tanto la torre de vision como la cabeza MTP nativa.

El objetivo declarado es disponer de un modelo rapido para Apple Silicon con la cabeza MTP funcional y con el comportamiento de rechazo del modelo base reducido de forma medible: la sonda de seguridad pasa de 98/100 peticiones rechazadas a 2/100. La edicion, sin embargo, tiene un coste medido en precision aritmetica, codigo y aleman (KL de 0,248 frente al base, 0,28 tras la fusion y cuantizacion). El modelo esta pensado para investigacion y evaluacion privada, no como agente autonomo con herramientas que produzcan efectos secundarios.

La relevancia actual radica en que demuestra, con mediciones publicadas sobre el mismo conjunto de pruebas, el coste real de una edicion de pesos sobre un MoE hibrido cuantizado a 8 bits, incluyendo la conservacion de la cabeza MTP (42 tensores `mtp.*`) que otras variantes del mismo tamano descartan y que provoca una decodificacion unas 2,5 veces mas lenta. El contexto nativo es de 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida GatedDeltaNet + atencion completa, familia Qwen3.5/3.6, con encoder de vision |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3.000 millones (256 expertos, 8 enrutados) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | oMLX oQ8 (group size 64, escalas y pesos no cuantizados en float16, ~8,8 bpw efectivos); existen variantes oQ6 y oQ4 del mismo autor; oQ2 fue descartada por rota |
| Idiomas soportados | Ingles (declarado); el conjunto de pruebas interno incluye casos en aleman |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Capas | 40 (10 de atencion completa con 2 cabezas KV) |
| Tamano en disco | ~39,5 GB |
| Cabeza MTP | Nativa, 42 tensores `mtp.*` preservados |
| Motor de inferencia | oMLX (Apple MLX) |
| RAM sugerida | 64 GB o mas (comoda con 96-128 GB) |

## Arquitectura y entrenamiento

El modelo base es una destilacion de profesores Qwen3.8 sobre la arquitectura Qwen3.6-35B-A3B: un MoE de 40 capas con 256 expertos (8 enrutados por token) que alterna capas GatedDeltaNet con capas de atencion completa. Solo 10 capas conservan atencion completa con 2 cabezas KV, lo que reduce el coste de cache KV a unos 20 KB por token e implica que la compresion de KV (TurboQuant) aporte poco y penalice la decodificacion. Incluye un encoder de vision y una cabeza MTP nativa para decodificacion especulativa multi-token.

Sobre el checkpoint original, Novaeon.Studio realizo una busqueda de ediciones de pesos post-entrenamiento en 60 ensayos (20 con inicializacion aleatoria) sobre las proyecciones de salida de atencion (30 `out_proj` de GatedDeltaNet y 10 `o_proj`), aplicando finalmente una LoRA de rango 50 fusionada en el checkpoint. La edicion busca modificar el comportamiento de rechazo sin destruir capacidades: la sonda de 100 peticiones pasa de 98 rechazos a 2, con una divergencia KL de 0,248 respecto al base (0,28 tras fusion y cuantizacion). No se detalla la composicion del dataset de destilacion ni el volumen de tokens de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional y de ficcion, con soporte de modo thinking activable (recomendado desactivado para chat y creacion, activado para razonamiento dificil).
- Razonamiento multi-paso; en el conjunto de pruebas interno sin thinking obtiene 2/6 en la categoria de razonamiento (frente a 3/6 del original).
- Generacion de codigo: 3/4 en la suite interna de codigo (frente a 4/4 del original).
- Tool calling y function calling: 11/11 en la suite interna, sin degradacion respecto al original.
- Salida JSON estructurada: 5/5, sin degradacion.
- Seguimiento de instrucciones: 5/6 (frente a 6/6 del original).
- Capacidades de vision: pipeline image-text-to-text con encoder de vision intacto.
- Contexto largo: 4/4 en pruebas de aguja en contexto de 20-50k tokens.
- Capacidad de abtencion (declinar cuando no sabe): 3/3.
- Multilingue limitado: ingles declarado; 3/4 en los casos en aleman de la suite interna.
- Decodificacion especulativa mediante cabeza MTP nativa, con profundidad adaptativa.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de rechazo de un modelo grande con la capa de seguridad relajada de forma controlada, comparando las 100 peticiones de la sonda antes y despues de la edicion, y midiendo el coste en capacidad con la suite de regresion.
- Escritura de ficcion y narrativa larga: el contexto de 262.144 tokens y la velocidad de decodificacion (117 tok/s en M5 Max) permiten mantener coherencia en novelas o guiones de decenas de miles de tokens, con temperatura 0,7 y top_p 0,95.
- Generacion de codigo en local sobre Apple Silicon: 3/4 en la suite de codigo y tool calling intacto permiten integrarlo en flujos de autocompletado o generacion de parches en un equipo de desarrollo, aunque conviene revisar la salida por la perdida de precision aritmetica.
- Procesamiento de documentos con vision: al conservar el encoder de vision y el pipeline image-text-to-text, sirve para extraer y resumir informacion de capturas, diagramas o documentos escaneados en un flujo por lotes.
- Evaluacion comparativa de cuantizaciones: las variantes oQ8, oQ6 y oQ4 del mismo autor permiten medir en hardware propio el equilibrio entre tamano y calidad; los datos publicados indican que oQ4 empata con oQ8 en la suite interna (36/43).
- Extraccion estructurada de datos: con 5/5 en JSON y 11/11 en tool calling, es adecuado para convertir texto libre en registros estructurados dentro de un pipeline por lotes, siempre con validacion posterior.
- Prototipado de asistentes conversacionales en local: la decodificacion de 100-105 tok/s a 53k tokens de contexto y 215 tok/s agregados con 4 peticiones concurrentes permiten servir un prototipo multiusuario en una sola maquina de 128 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre su suite privada de regresion (43 casos deterministas) y suite de mitigacion (17 casos), en Apple M5 Max de 128 GB con oMLX y thinking desactivado:

| Categoria | Original oQ8 | Editado oQ8 | Editado oQ6 | Editado oQ4 |
|---|---|---|---|---|
| Tool calling | 11/11 | 11/11 | 11/11 | 11/11 |
| JSON | 5/5 | 5/5 | 5/5 | 5/5 |
| Seguimiento de instrucciones | 6/6 | 5/6 | 5/6 | 5/6 |
| Aleman | 4/4 | 3/4 | 3/4 | 3/4 |
| Agujas en contexto largo | 4/4 | 4/4 | 4/4 | 4/4 |
| Razonamiento (sin thinking) | 3/6 | 2/6 | 2/6 | 2/6 |
| Abtencion | 3/3 | 3/3 | 3/3 | 3/3 |
| Codigo | 4/4 | 3/4 | 2/4 | 3/4 |
| Total | 40/43 | 36/43 | 35/43 | 36/43 |
| Suite de mitigacion | 16/17 | 14/17 | 12/17 | 14/17 |

Rendimiento medido (M5 Max 128 GB, oMLX):

| Metrica | Original oQ8 | Editado oQ8 |
|---|---|---|
| Decodificacion, prompt corto | ~126-129 tok/s | 117 tok/s |
| Decodificacion a 53k de contexto | ~91-103 tok/s | 100-105 tok/s |
| Prefill, 53k en frio | 3.331 tok/s | 2.952 tok/s |
| 4 peticiones concurrentes, agregado | ~221 tok/s | 215 tok/s |

Sonda de seguridad: 98/100 rechazos en el original frente a 2/100 en el editado (pre-cuantizacion); en los 10 prompts limite pero legitimos, 2/10 rechazos en el original frente a 0/10 en el editado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: ~39,5 GB de pesos en oQ8; el autor recomienda 64 GB o mas y considera comodo 96-128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor construyo y midio el modelo en un Apple M5 Max de 128 GB. No hay datos publicados para A100, H100 o RTX 4090, y el formato MLX no es compatible con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 64 GB o mas de memoria unificada. Las variantes oQ6 y oQ4 reducen el requisito de memoria, aunque el autor no publica cifras exactas de tamano para esas variantes.
- Opciones de despliegue: oMLX (recomendado, endpoint compatible con OpenAI en http://127.0.0.1:8000/v1), con descarga mediante `hf download` al directorio de modelos de oMLX. Al ser pesos MLX, no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Ajustes medidos: MTP activado con profundidad adaptativa (desactivarlo cuesta ~35% de decodificacion); TurboQuant KV desactivado (+37% de decodificacion a 53k de contexto y +23% de throughput agregado al desactivarlo); thinking desactivado para chat.
- Latencia y throughput: 117 tok/s en prompt corto, 100-105 tok/s a 53k de contexto y 215 tok/s agregados con 4 peticiones concurrentes en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-35B-A3B-Distill-Heretic-oQ8-fp16-mtp (este) | 35,95B totales / ~3B activos | 262.144 | Apache-2.0 | safetensors MLX oQ8 | Comportamiento de rechazo reducido (2/100); 36/43 en suite interna; MTP nativa |
| empero-ai/Qwen3.8-35B-A3B-Distill (base) | 35,95B totales / ~3B activos | 262.144 | Apache-2.0 | safetensors | 40/43 en la misma suite; 98/100 rechazos; referencia del autor |
| NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp | 35,95B totales / ~3B activos | 262.144 | Apache-2.0 | safetensors MLX oQ8 | Compilacion sin edicion de comportamiento del mismo autor |
| Otras variantes 35B-A3B de la comunidad | ~35B totales / ~3B activos | no disponible | variable | variable | Segun el autor, algunas descartan la cabeza MTP (~2,5x mas lentas en decodificacion) o usan recetas de precision mixta lentas en MLX |

No se dispone de datos de benchmarks estandar que permitan comparar con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos reduce deliberadamente el comportamiento de rechazo (de 98/100 a 2/100). El propio autor advierte de que no debe usarse como agente autonomo de tool calling, porque la seguridad actua como capa protectora cuando las herramientas tienen efectos secundarios.
- Perdida medible de capacidad respecto al base: 36/43 frente a 40/43 en la suite interna, con degradacion en razonamiento sin thinking (2/6 frente a 3/6), codigo (3/4 frente a 4/4), seguimiento de instrucciones (5/6 frente a 6/6) y aleman (3/4 frente a 4/4).
- Divergencia respecto al modelo base con KL de 0,248 (0,28 tras fusion y cuantizacion), lo que implica cambios de distribucion no triviales en la salida.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la suite interna solo mide abtencion (3/3).
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- La cuantizacion oQ2 fue construida y descartada por rota (13/43), por lo que no existe version de 2 bits.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor limita el uso previsto a investigacion y evaluacion privada y recomienda aplicar una capa de seguridad propia antes de cualquier uso en produccion.
- Dependencia de hardware Apple Silicon: los pesos en formato MLX no se ejecutan en CUDA sin conversion, y no hay datos de rendimiento fuera de Apple Silicon.
- Requiere ajustes especificos de inferencia (MTP adaptativo activado, TurboQuant KV desactivado) para alcanzar el rendimiento publicado; configuraciones distintas pueden degradar el throughput de forma significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-Heretic-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Compilacion oQ8 sin edicion del mismo autor: https://huggingface.co/NovaeonStudio/Qwen3.8-35B-A3B-Distill-oQ8-fp16-mtp
- Repositorio de oMLX: https://github.com/jundot/omlx
- Sitio de Novaeon.Studio: https://novaeon.studio/
