# NekoPatsu/Qwen3.5-Sydney-9B-LoRA-GGUF

## Resumen

Qwen3.5-Sydney-9B-LoRA-GGUF es un repositorio de adaptadores LoRA en formato GGUF para llama.cpp, derivados de los modelos Atonelia/Qwen3.5-Sydney-9B (variante no-thinking) y Atonelia/Qwen3.5-Sydney-9B-think (variante con etiquetas think). Lo publica el usuario NekoPatsu y su proposito es ofrecer los adaptadores Sydney (una personalidad/estilo conversacional concreto) como ficheros LoRA independientes de 61,06 MiB, en lugar de un modelo fusionado completo. Se pueden aplicar dinamicamente sobre cualquier GGUF base de Qwen3.5-9B mediante la opcion `--lora` de llama.cpp, sin necesidad de descargar un modelo fusionado adicional.

El repositorio no contiene pesos completos del modelo base, sino dos adaptadores LoRA cuantizados (WQ-Q8_0) con rango 16 y alpha 32, que cubren las 10 proyecciones de las 32 capas del transformer Qwen3.5. La relevancia actual reside en su enfoque de cuantizacion especifica para LoRA: reequilibrado ortogonal por SVD antes de cuantizar, permutacion de cabezas V para la atencion linear Gated DeltaNet de Qwen3.5 y almacenamiento mixto (lora_a en Q8_0, lora_b en F16), lo que reduce el tamano a un tercio del F32 manteniendo precision.

La licencia es Apache-2.0, heredada del modelo upstream, y los idiomas declarados son chino e ingles. No se han publicado datos de rendimiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5-9B con atencion linear Gated DeltaNet |
| Parametros totales | No disponible para el adaptador (r=16, alpha=32, 400 tensores en 32 capas); el modelo base es de 9B segun su denominacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WQ-Q8_0: lora_a en Q8_0, lora_b en F16 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene dos adaptadores LoRA de rango 16 y alpha 32, con 400 tensores distribuidos en 32 capas y 10 tipos de proyeccion (`in_proj_qkv`, `in_proj_z`, `out_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El modelo base Qwen3.5-9B emplea atencion linear Gated DeltaNet, y el adaptador aplica la permutacion de cabezas V (`grouped -> tiled`) necesaria para alinear los tensores con el layout `qwen35` de llama.cpp. Antes de cuantizar, cada par de bajo rango (A, B) se reequilibra mediante QR y SVD reducida, de modo que W = BA = (U√S)(√S Vᵀ), lo que iguala la escala de valores singulares entre A y B y reduce el ruido de cuantizacion manteniendo equivalencia matematica en FP32.

El almacenamiento usa precision mixta nativa de ggml: las 200 matrices `lora_a` (ne0 = 4096 o 12288) se cuantizan a Q8_0 con `ggml_quantize_chunk`, mientras que las 200 matrices `lora_b` (ne0 = 16, menor que el block_size de 32) permanecen en F16. El resultado son ficheros de 61,06 MiB frente a aproximadamente 91 MiB en F16 o 183 MiB en F32. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en los adaptadores originales.

## Capacidades

- Generacion de texto conversacional con la personalidad Sydney, aplicable como LoRA sobre cualquier GGUF base de Qwen3.5-9B.
- Dos variantes: no-thinking (respuesta directa) y thinking (razonamiento con etiquetas think), seleccionables mediante el fichero de adaptador y los parametros `-rea` y `--reasoning-budget`.
- Intercambio en caliente de adaptadores (`--lora` y `--lora-scaled`) sin recargar el modelo base.
- Ajuste de intensidad del LoRA mediante `--lora-scaled` (por ejemplo, factor 0.8) al combinarlo con bases Qwen3.5-9B distintos.
- Capacidades del modelo base Qwen3.5-9B (razonamiento, codigo, matematicas, tool calling, agentes): no detalladas en la informacion proporcionada para este repositorio.
- Soporte multilingue limitado a chino e ingles segun los metadatos.

## Casos de uso

- Personalizacion de un asistente conversacional: aplicar el LoRA no-thinking sobre un GGUF base Qwen3.5-9B para dotar al asistente de la personalidad Sydney sin duplicar el almacenamiento del modelo completo.
- Despliegue con modo de razonamiento: usar la variante think con `--reasoning-budget -1` en llama-server para tareas que requieren cadena de pensamiento antes de responder.
- Comparacion A/B de estilos: mantener un unico modelo base cargado y alternar entre el adaptador no-thinking y el think para evaluar diferencias de calidad y latencia.
- Experimentacion con bases alternativas: combinar el adaptador con bases Qwen3.5-9B no censurados (por ejemplo, heretic-v2 o Uncensored-HauhauCS-Aggressive) y ajustar la fuerza del LoRA con `--lora-scaled`.
- Integracion en pipelines llama.cpp existentes: sustituir un modelo fusionado por base + LoRA para reducir el espacio en disco y el tiempo de descarga en entornos con varios estilos.
- Investigacion sobre cuantizacion de LoRA: el reequilibrado SVD y la precision mixta Q8_0/F16 sirven como referencia reproducible para estudiar el impacto de la cuantizacion en adaptadores de bajo rango.
- Prototipado en hardware consumer: al necesitar solo el GGUF base cuantizado mas 61 MiB de adaptador, el coste de VRAM y disco se reduce frente a mantener varias versiones fusionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del GGUF base Qwen3.5-9B elegido y de su cuantizacion (el adaptador anade solo 61,06 MiB).
- GPU recomendadas: no disponible en la informacion proporcionada; la inferencia se realiza con llama.cpp y `-ngl 99` para descargar todas las capas en GPU.
- GPU consumer: no se especifica compatibilidad; al ser llama.cpp con GGUF, es aplicable a GPUs consumer con VRAM suficiente para el modelo base cuantizado, pero no se dan cifras.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), con flags `-ngl 99 -fa on`, parametros de muestreo `--temp 0.7 --top-p 0.9 --top-k 20 --presence-penalty 0.2 --repeat-penalty 1.15` y control de razonamiento con `-rea on/off` y `--reasoning-budget`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| NekoPatsu/Qwen3.5-Sydney-9B-LoRA-GGUF | Adaptador LoRA GGUF | 61,06 MiB por variante | No disponible | Apache-2.0 | Dos variantes (thinking / no-thinking), r=16, alpha=32 |
| Atonelia/Qwen3.5-Sydney-9B | LoRA upstream | No disponible | No disponible | Apache-2.0 | Origen del adaptador no-thinking |
| Atonelia/Qwen3.5-Sydney-9B-think | LoRA upstream | No disponible | No disponible | Apache-2.0 | Origen del adaptador thinking |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | Modelo base completo | 9B (segun denominacion) | No disponible | No disponible | Base de entrenamiento original y base GGUF compatible |

## Limitaciones y advertencias

- El repositorio contiene solo adaptadores LoRA; no es un modelo autonomo y requiere un GGUF base Qwen3.5-9B compatible para funcionar.
- El alcance del recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- Idiomas soportados limitados a chino e ingles; el rendimiento en castellano no esta documentado.
- No hay benchmarks ni evaluaciones publicadas que respalden la calidad del adaptador frente a otras alternativas.
- La licencia Apache-2.0 se hereda del upstream; conviene verificar las condiciones de los modelos base con los que se combine (por ejemplo, bases no censuradas pueden tener licencias distintas).
- El uso de `--lora-scaled` con bases distintas a las originales puede alterar el comportamiento esperado; no hay garantias de calidad fuera de la combinacion recomendada.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia declarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/Qwen3.5-Sydney-9B-LoRA-GGUF
- Modelo base (no-thinking): https://huggingface.co/Atonelia/Qwen3.5-Sydney-9B
- Modelo base (thinking): https://huggingface.co/Atonelia/Qwen3.5-Sydney-9B-think
- Base de entrenamiento original: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Base GGUF alternativa mencionada: HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive (sin URL completa en la informacion proporcionada)
- README en chino: ./README_zh.md (relativo al repositorio)
