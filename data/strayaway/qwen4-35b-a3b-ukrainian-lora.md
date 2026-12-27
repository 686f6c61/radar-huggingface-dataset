# strayaway/Qwen4-35B-A3B-Ukrainian-LoRA

## Resumen
Qwen4-35B-A3B-Ukrainian-LoRA es un adaptador LoRA (v2.0) publicado por el usuario strayaway sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a mejorar la calidad del ucraniano generado sin degradar el ingles ni el codigo. No es un adaptador de "mas inteligencia": el conocimiento y el razonamiento se mantienen al nivel del modelo base; lo que corrige son defectos linguisticos concretos observados en la salida del base, como palabras medio en latin (`менторing`, `коrutинами`), caracteres chinos intercalados en frases (`加密`), calcos del ruso y respuestas excesivamente largas o cortadas. El adaptador viene en formato PEFT (safetensors) y tambien como GGUF para usar con llama.cpp junto a los cuantizados de Unsloth. Su relevancia actual radica en que demuestra un caso de ajuste fino muy acotado (solo proyecciones `shared_expert`, 440 tensores, 50,2 MB) que corrige fallos de idioma y formato con impacto minimo en el resto de capacidades. El repositorio es pequeno (0,3 GB) y acumula 276 descargas desde su creacion el 19 de diciembre de 2026.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base MoE Qwen4-35B-A3B; el adaptador solo modifica proyecciones `shared_expert` (440 tensores, 50,2 MB), sin tocar expertos enrutados ni la cabeza MTP |
| Parametros totales | No disponible (la model card no desglosa el tamano del adaptador en parametros; el repo pesa 0,3 GB) |
| Parametros activos | No disponible (el nombre del base sugiere 3B activos, dato no confirmado en la model card) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 32768` |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF f16 (`unsloth` y `standard`) y safetensors; los cuantizados del base recomendados son `UD-IQ4_XS` (32,0 GB) y `UD-IQ3_S` (29,8 GB), y existe una version fusionada en `UD-Q4_K_XL` (37,6 GB) |
| Idiomas soportados | Ucraniano (`uk`) e ingles (`en`), segun los tags y la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT: `adapter_model.safetensors` y `adapter_config.json`; GGUF: `Qwen4-35B-A3B-Ukrainian-LoRA-v2.0-unsloth-f16.gguf` (50,2 MB) y `Qwen4-35B-A3B-Ukrainian-LoRA-v2.0-standard-f16.gguf` (38,4 MB) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo de lenguaje con arquitectura MoE (el nombre indica 35B totales y 3B activos, aunque la model card no lo detalla) y cabeza MTP para decodificacion especulativa. La innovacion del adaptador v2.0 es que solo entrena las proyecciones `shared_expert` (440 tensores), dejando intactos los expertos enrutados y la cabeza MTP, lo que reduce el riesgo de degradar capacidades generales y mantiene el adaptador en 50,2 MB. El entrenamiento usa LoRA+ con ratio 4x, NEFTune y un conjunto auditado de 3.016 ejemplos. La model card indica que el adaptador no toca la torre de vision; para multimodalidad se sigue usando el `mmproj` de Unsloth.

## Capacidades
- Generacion de texto en ucraniano con correccion de palabras medio en latin y caracteres CJK intercalados (0 tokens defectuosos en 57 prompts evaluados en v2.0).
- Generacion en ingles sin regresiones apreciables, segun la evaluacion de la model card.
- Generacion de codigo: HumanEval pass@1 con thinking desactivado sube de 84,8% (v1.0) a 89,0% (v2.0); con thinking activado obtiene 92,1%.
- Razonamiento matematico: GSM8K (primeras 150 preguntas) con 96,7% sin thinking y 97,3% con thinking.
- Modo thinking (etiquetas think) soportado por el base y evaluado por el autor; el adaptador no lo elimina, aunque con el cap de 8.192 tokens 2 respuestas de HumanEval (on) se cortaron antes de emitir codigo.
- Multilingue limitado a ucraniano e ingles; no hay evidencia en la model card de otros idiomas.
- Vision heredada del base usando el `mmproj-BF16.gguf` de Unsloth (el adaptador no modifica la torre de vision).
- Decodificacion especulativa MTP compatible con `llama.cpp` (`--spec-type draft-mtp --spec-draft-n-max 2`).
- No se documenta soporte de tool calling ni de agentes multi-paso en la model card.

## Casos de uso
- Atencion al cliente en ucraniano: el adaptador elimina palabras hifridas con latin y caracteres chinos que aparecen en respuestas del base, lo que reduce el riesgo de respuestas incomprensibles en produccion; encaja en un chat multi-turno con 32K de contexto usando `UD-IQ4_XS` y llama.cpp.
- Generacion de documentacion tecnica en ucraniano: la evaluacion de textos largos (`long`, 5 prompts) pasa de 40% de salidas limpias en el base a 100% en v2.0, por lo que es adecuado para articulos, manuales y notas extensas sin calcos ni truncamientos.
- Asistentes de codigo para desarrolladores ucranianos: con HumanEval pass@1 del 89,0% (thinking off) y 92,1% (thinking on), puede usarse como modelo local de autocompletado o generacion de funciones en entornos donde no se quieren enviar datos a la nube.
- Despliegue en portatiles o mini-PC con iGPU: el ejemplo de la model card reporta ~24,6 tok/s en una Radeon 780M con DDR5-5600 y llama.cpp Vulkan, suficiente para asistencia interactiva en local con un cuantizado `UD-IQ4_XS`.
- Traduccion y reescritura ingles-ucraniano: el adaptador no toca el ingles y corrige calcos y mezclas, por lo que sirve como paso de post-edicion en pipelines de traduccion automatica.
- Integracion con vision: combinando el base con `mmproj-BF16.gguf` se pueden describir imagenes en ucraniano; util para catalogacion de documentos o accesibilidad.
- Evaluacion comparativa interna: el autor propone usarlo como banco de pruebas de LoRA sobre MoE y MTP, ya que el adaptador es diminuto y reproducible con llama-server.

## Benchmarks y rendimiento
Todos los resultados v2.0 se ejecutaron sobre `UD-IQ4_XS` con llama.cpp Vulkan (temperature=0, seed=42). Segun el autor, los prompts son propios y no provienen de `lm-evaluation-harness`, por lo que las columnas deben compararse entre si y no con leaderboards externos.

| Metrica | Base | v1.0 | v2.0 (`UD-IQ4_XS`) |
|---|---:|---:|---:|
| Respuestas en ucraniano limpias (`off`, 26 prompts) | 17 (65,4%) | 24 (92,3%) | 26 (100%) |
| Textos largos en ucraniano limpios (`long`, 5 prompts) | 2 (40,0%) | 4 (80,0%) | 5 (100%) |
| Palabras hifridas latin/CJK rotas (`off` + `long`) | 8 | 0 | 0 (tambien 0 en `on`) |
| Respuestas cortadas (`off` 1024, `long` 4096) | 9 | 1 | 0 |
| Global-MMLU ucraniano (200 muestras, `off`) | 64,5% | 65,0% | 68,5% |
| GSM8K (primeras 150), `off` / `on` | 98,0% / 98,0% | 98,0% / 96,0% | 96,7% / 97,3% |
| HumanEval pass@1 (164), `off` | 92,7% | 84,8% | 89,0% |
| HumanEval pass@1 (164), `on` | 95,1% | 93,3% | 92,1% |

Notas del autor: las filas de base y v1.0 para GSM8K y HumanEval se ejecutaron en `UD-IQ3_S`; el +3,5 pp en MMLU-UK sobre 200 muestras se interpreta como "no se pierde conocimiento", no como mejora probada. En HumanEval (on), 2 respuestas de v2.0 alcanzaron el limite de 8.192 tokens antes de emitir codigo. En la prueba A/B a ciegas, v2.0 vencio 25-1 en calidad global y 26-2 en naturalidad sobre base en `UD-IQ4_XS` con 31 prompts.

## Requisitos de hardware
- El adaptador en si ocupa 50,2 MB en GGUF f16 (`unsloth`) o 76,8 MB en safetensors; el coste real de VRAM lo determina el modelo base.
- VRAM/RAM estimada: el base cuantizado `UD-IQ4_XS` ocupa 32,0 GB y `UD-IQ3_S` 29,8 GB; la version fusionada `UD-Q4_K_XL` ocupa 37,6 GB. El autor sugiere `UD-IQ3_S` si la RAM es ajustada.
- GPU: no hay lista oficial de GPU recomendadas; el ejemplo de la model card usa una Radeon 780M (iGPU) con Vulkan y DDR5-5600, lo que indica que el base cabe en hardware no profesional con `UD-IQ4_XS`. En GPUs con 24 GB o mas se puede considerar `UD-IQ3_S` (29,8 GB requiere mas de 24 GB). Con 48 GB o mas, `UD-Q4_K_XL` (37,6 GB) es viable.
- Consumer GPU: no cabe en 16 GB ni 24 GB en `UD-IQ4_XS`; solo viendo por `UD-IQ3_S` (29,8 GB) sigue sin caber. Para consumer GPU de 32 GB o superior (por ejemplo, oficialmente no documentadas) podria evaluarse.
- Despliegue: compatible con llama.cpp/llama-server (via `--lora` y `--spec-type draft-mtp`), PEFT/transformers/Unsloth para safetensors. No se menciona vLLM, TGI ni Ollama en la model card; Ollama al no documentar LoRA GGUF en la card, se considera no verificado.
- Latencia y throughput: ~24,6 tok/s en prosa ucraniana con Radeon 780M, DDR5-5600, llama.cpp Vulkan y MTP draft 2. El autor indica que es ~2% inferior a v1.0 (25,2 tok/s) y ~9% inferior al base (27,0 tok/s).

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| Qwen4-35B-A3B (base) | MoE completo | 35B totales / 3B activos segun nombre | No disponible | HumanEval 92,7% (off, `UD-IQ3_S`) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Ukrainian-LoRA v1.0 | LoRA | 28,5-40,3 MB de adaptador | No disponible | HumanEval 84,8% (off) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Ukrainian-LoRA v2.0 (este) | LoRA | 50,2 MB (GGUF f16) | No disponible en card (ejemplo 32K) | HumanEval 89,0% (off) / 92,1% (on) | Apache-2.0 | Hugging Face |
| strayaway/Qwen4-35B-A3B-Ukrainian-GGUF (fusionado) | Base + LoRA fusionado | No disponible | No disponible | Mantiene la cabeza MTP | Apache-2.0 | Hugging Face |

No se han encontrado en la informacion proporcionada otros adaptadores LoRA de ucraniano sobre Qwen4-35B-A3B.

## Limitaciones y advertencias
- Es un adaptador de calidad linguistica, no de conocimiento ni de razonamiento: el autor indica que el conocimiento y el razonamiento no suben respecto al base.
- En HumanEval con thinking activado, v2.0 queda por debajo del base (92,1% frente a 95,1%) y 2 respuestas se cortan por el cap de 8.192 tokens en thinking; conviene vigilar esa configuracion.
- El MMLU-UK de 68,5% sobre 200 muestras tiene un margen de error que el propio autor reconoce como alta varianza; no debe interpretarse como mejora de conocimiento.
- Sesgos del base: no hay evaluacion especifica de sesgos en la model card.
- Riesgo de alucinacion: heredado del base; el adaptador no lo mitiga ni lo aumenta segun la evaluacion.
- Cobertura idiomatica solo demostrada para ucraniano e ingles; no hay validacion en castellano ni en otros idiomas.
- Compatibilidad de GGUF: el fichero `standard-f16` esta etiquetado como "untested" por el autor; el recomendado es el `unsloth-f16`.
- La cabeza MTP queda intacta en el adaptador LoRA, pero la version fusionada `UD-Q4_K_XL` indica explicitamente que conserva la cabeza MTP; no hay garantia documentada para otras fusiones.
- Uso comercial: Apache-2.0 permite uso comercial, pero debe cumplirse la licencia del modelo base; la model card no añade restricciones propias.
- El repo tiene 276 descargas y 0 likes: comunidad reducida, sin historial de incidencias publicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-LoRA
- Repositorio GGUF fusionado: https://huggingface.co/strayaway/Qwen4-35B-A3B-Ukrainian-GGUF
- Base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados Unsloth del base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
