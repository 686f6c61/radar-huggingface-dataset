# Tonic/halo-full-luciole1b-i4-dq

## Resumen

`Tonic/halo-full-luciole1b-i4-dq` es una copia de evaluacion en bf16 de un artefacto cuantizado en int4 derivado de `OpenLLM-France/Luciole-1B-Instruct-1.1`. Lo publica el usuario Tonic dentro de la coleccion EuskaQuant y de la pista "weight-space" de la competicion Halo (`halo-competition`, `ft-hf`). El modelo no se ha entrenado desde cero: los pesos del ancestro se generaron mediante un escritor ("F writer") que emitio 1.282 bloques de pesos como cargas cuantizadas en int4 (bits=4, bloque de 64, 256 pesos por bloque emitido) repartidos en 192 shards reanudables.

El artefacto original `Tonic/halo-full-luciole1b-i4` almacena codigos int8 mas escalas por bloque (`quant_meta.json`), y esta variante `-dq` deshace la cuantizacion bloque a bloque (`q * scale`) para devolver los pesos a bf16, de modo que el modelo sea directamente ejecutable con `transformers` y sirva para evaluaciones cara a cara con el ancestro. Tiene 1.319.309.312 parametros (1,32 mil millones) y un repositorio de 2,6 GB.

Su relevancia es experimental: documenta el coste de calidad de un pipeline de generacion de pesos en espacio de pesos con cuantizacion int4 frente al modelo original. Los resultados publicados muestran un deterioro claro (perplejidad 2,6501 frente a 1,4383 del ancestro, ratio 1,843; MMLU val QA 0,110 frente a 0,120), por lo que debe tratarse como material de investigacion y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (misma arquitectura que OpenLLM-France/Luciole-1B-Instruct-1.1; tag `nemotron` en el Hub) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 con bloque de 64 (artefacto `-i4`); esta copia `-dq` esta de-cuantizada a bf16 |
| Idiomas soportados | no disponibles (el ancestro Luciole-1B-Instruct-1.1 es un modelo frances; no se detalla en la informacion proporcionada) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16 en `-dq`; int8 codes + `quant_meta.json` en `-i4`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `OpenLLM-France/Luciole-1B-Instruct-1.1`, un transformer decoder-only de aproximadamente 1,3 mil millones de parametros, etiquetado en el Hub con el tag `nemotron`. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el ancestro.

El proceso de creacion de este artefacto es el aspecto tecnico distintivo. En la pista "weight-space" de Halo, un "F writer" (`Tonic/halo-ws-f-sft-luciole1b`) emitio los 1.282 bloques de pesos del ancestro como cargas cuantizadas en int4 con bloque de 64 y 256 pesos por bloque, distribuidos en 192 shards reanudables del dataset `Tonic/halo-full-luciole1b`. El script `competition/daytona_fullgen.py matfull --bits 4` reensambla los codigos brutos en el artefacto int4 (codigos int8 mas escalas en `quant_meta.json`). Esta variante `-dq` aplica la de-cuantizacion `q * scale` por cada bloque de 64 pesos para obtener un modelo bf16 ejecutable. Segun la model card, no se generaron tokens nuevos para el artefacto int4: es el dato generado, empaquetado.

## Capacidades

- Generacion de texto autoregresiva en formato conversacional (tag `conversational`, pipeline `text-generation`).
- Compatibilidad con `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`, con `device_map="auto"`.
- Etiqueta `endpoints_compatible` en el Hub, lo que indica compatibilidad con endpoints de inferencia gestionados.
- Razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el ancestro es un modelo en frances, pero no se documenta el soporte de otros idiomas.

## Casos de uso

- Evaluacion comparativa de pipelines de cuantizacion: el modelo sirve para medir el impacto de generar pesos en int4 (bloque de 64) frente al ancestro en bf16 usando el mismo harness, con perplejidad y MMLU val QA como metricas.
- Investigacion en "weight-space generation": permite reproducir y auditar el proceso del F writer y el reensamblado de shards descrito en el repositorio de codigo.
- Banco de pruebas de de-cuantizacion: validar que la rutina `q * scale` por bloque de 64 reproduce fielmente el artefacto int4 antes de integrarlo en un pipeline de inferencia.
- Prototipado de inferencia en `transformers`: al estar en bf16 y ser directamente cargable con `AutoModelForCausalLM`, sirve para pruebas rapidas de generacion conversacional en entornos de desarrollo.
- Docencia y divulgacion sobre cuantizacion: el par `-i4` / `-dq` ilustra de forma concreta el coste de calidad de la cuantizacion int4 con escalas por bloque.
- Referencia negativa en seleccion de modelos: los datos publicados (ratio de perplejidad 1,843 y caida de 0,010 en MMLU) lo convierten en un caso documentado de cuando no desplegar un artefacto cuantizado en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados cara a cara con el ancestro correcto bajo el mismo harness:

| Metrica | Producido (`-i4-dq`) | Ancestro | Delta |
|---|---|---|---|
| Perplejidad | 2,6501 | 1,4383 | ratio 1,843 |
| MMLU val QA (n=300) | 0,110 | 0,120 | -0,010 |

Como referencia, la model card indica que la variante bf16 `Tonic/halo-full-luciole1b` obtiene ratio 0,848 en perplejidad y +0,063 en MMLU. Los ficheros `h2h_full-i4*.json` estan en el dataset `Tonic/halo-demo-v1`. No se han publicado otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,6 GB solo para pesos (1,32 mil millones de parametros a 2 bytes), mas la cache KV y el overhead del runtime; en la practica, entre 3 y 4 GB para contexto corto.
- VRAM estimada con el artefacto int4 (`-i4`, bloque de 64): alrededor de 0,7 GB de pesos mas escalas, aunque esta copia `-dq` se distribuye ya en bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque en las de gama alta quedara muy infrautilizada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con `device_map="auto"` (metodo documentado en la model card). No se documentan recetas para vLLM, llama.cpp, Ollama o TGI, y el formato bf16 safetensors no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (perplejidad / MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tonic/halo-full-luciole1b-i4-dq` (este) | 1,32 B | no disponible | 2,6501 / 0,110 | no disponible | Hugging Face, bf16 safetensors |
| `Tonic/halo-full-luciole1b` (bf16) | 1,32 B | no disponible | ratio 0,848 / +0,063 vs ancestro | no disponible | Hugging Face, bf16 safetensors |
| `Tonic/halo-full-luciole1b-i4` (int4) | 1,32 B | no disponible | artefacto compacto, requiere de-cuantizar | no disponible | Hugging Face, int8 codes + `quant_meta.json` |
| `OpenLLM-France/Luciole-1B-Instruct-1.1` (ancestro) | ~1,3 B | no disponible | 1,4383 / 0,120 | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Deterioro de calidad medido: perplejidad 1,843 veces peor que el ancestro y MMLU val QA 0,010 puntos por debajo, con una muestra pequena (n=300). No es adecuado para uso en produccion sin una evaluacion propia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el deterioro de perplejidad sugiere mayor probabilidad de generaciones incoherentes.
- Licencia no disponible: no se especifica la licencia ni del artefacto ni del ancestro, por lo que no puede confirmarse el uso comercial.
- Idiomas no disponibles en los metadatos; el ancestro es un modelo frances y no hay garantia de comportamiento en castellano.
- Longitud de contexto no disponible.
- Es una copia de evaluacion (`-dq`) generada por de-cuantizacion, no un modelo entrenado de forma independiente; los pesos son una reconstruccion aproximada de los originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento.
- No se documentan recetas de despliegue fuera de `transformers` (sin GGUF ni soporte conocido de llama.cpp/Ollama).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-full-luciole1b-i4-dq
- Artefacto int4 original: https://huggingface.co/Tonic/halo-full-luciole1b-i4
- Variante bf16: https://huggingface.co/Tonic/halo-full-luciole1b
- Escritor F (weight-space): https://huggingface.co/Tonic/halo-ws-f-sft-luciole1b
- Dataset de shards: https://huggingface.co/datasets/Tonic/halo-full-luciole1b
- Dataset de resultados head-to-head: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Coleccion EuskaQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Codigo: https://github.com/Josephrp/halo-1/tree/submission
- Explicacion narrativa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Space con explicacion interactiva: https://huggingface.co/spaces/Tonic/halo-weightspace
- Modelo ancestro: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
