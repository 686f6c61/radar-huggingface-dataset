# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp es un cabezal de borrador (draft head) independiente de decodificacion especulativa de profundidad 3, extraido del modelo base `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, que a su vez es un fine-tune de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario spellbreak en Hugging Face como artefacto auxiliar para acelerar la inferencia del modelo principal cuantizado a 4 bits en MLX.

El artefacto pesa 1,83 GB (tamano del repo: 1,8 GB) y esta pensado para emparejarse con `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit` dentro de `mlx-vlm >= 0.8.6`. No es un modelo de generacion de texto autonomo: es el modulo MTP (`mistral5_mtp`) que propone tokens candidatos que el modelo principal verifica, reduciendo la latencia por token en hardware Apple Silicon.

Su relevancia es practica: permite aplicar decodificacion especulativa a un modelo MoE de gran tamano cuantizado a 4 bits sin necesidad de un modelo borrador externo, manteniendo los expertos enrutados del MTP en formato nativo OCP MXFP4 y las proyecciones no expertas en 8 bits afines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (`mistral5_mtp`) de decodificacion especulativa, profundidad 3, con 512 expertos enrutados |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no debe inferirse el tamano del modelo a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 nativo (group_size=32, bits=4, mode=mxfp4); proyecciones no expertas en 8-bit affine (group_size=64) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El artefacto es un cabezal de borrador MTP (multi-token prediction) de profundidad 3, extraido del modelo `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`. Conserva 512 expertos enrutados del MTP en su formato nativo OCP MXFP4 (group_size=32, 4 bits, modo mxfp4) de forma bit-exacta, mientras que las proyecciones no expertas del MTP se han cuantizado a 8 bits afines con group_size=64; segun la model card, las 53 de 53 claves de parametros no expertas quedan verificadas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo etapas de RLHF o DPO. El modelo base es un fine-tune de `mistralai/NemoChonk-Nano-95B-A7B-Preview`; la model card no detalla la arquitectura completa del modelo principal mas alla de su caracter MoE y de la nomenclatura `A7B` (que sugiere 7B de parametros activos, aunque esta ficha no infiere datos no verificados).

## Capacidades

- Decodificacion especulativa de profundidad 3: propone hasta 3 tokens candidatos por paso para que el modelo principal los verifique.
- Integracion con `mlx-vlm >= 0.8.6` para emparejarse con el checkpoint MLX 4-bit del modelo principal.
- Preservacion bit-exacta de los expertos enrutados del MTP en MXFP4.
- Cuantizacion afin de 8 bits en las proyecciones no expertas del cabezal.
- No es un modelo autonomo: no genera texto por si solo, no soporta tool calling, agentes ni capacidades multilingues por cuenta propia.
- No se documentan modos de razonamiento, vision ni audio en el artefacto.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: emparejar este cabezal con `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit` en `mlx-vlm >= 0.8.6` para reducir la latencia por token mediante decodificacion especulativa de profundidad 3.
- Servicio local de chat en Mac con chip Apple: desplegar el modelo principal en 4 bits junto a este borrador para mantener una ventana de contexto amplia sin salir de la memoria unificada del equipo.
- Prototipado de pipelines de generacion en MLX: usar el par modelo+borrador para medir el impacto real de la decodificacion especulativa en throughput antes de decidir un despliegue en produccion.
- Evaluacion de fine-tunes sin censura: aprovechar el checkpoint `uncensored` para tareas de investigacion sobre comportamiento del modelo en dominios sensibles, con el borrador MTP como acelerador.
- Integracion en herramientas de desarrollo sobre MLX: incorporar el par en cuadernos o scripts que usen `mlx-vlm` para generacion de texto con requisitos de baja latencia.
- Comparativas de cuantizacion: medir la diferencia de calidad y velocidad entre el checkpoint 4-bit con MTP y otras configuraciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada del borrador: aproximadamente 1,8 GB para el cabezal MTP (tamano del repo), adicionales a la memoria del modelo principal.
- Hardware objetivo: Apple Silicon (MLX), segun la libreria declarada (`mlx`) y el ecosistema `mlx-vlm`.
- GPU recomendadas: no disponibles; el artefacto esta orientado a chips Apple con memoria unificada, no a GPUs NVIDIA.
- Cabe en consumer GPU: no disponible para GPUs dedicadas; en Apple Silicon depende del modelo principal, no del borrador.
- Opciones de despliegue: `mlx-vlm >= 0.8.6`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp | Cabezal MTP (borrador) | 1,8 GB | safetensors MLX | Mistral 5 Ecosystem Open-Weight | Hugging Face (0 descargas) |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit | Modelo principal 4-bit | No disponible | safetensors MLX | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | Fine-tune completo | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parametros verificados para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo principal 4-bit y `mlx-vlm >= 0.8.6` no produce texto util.
- El recuento de parametros del repo no esta verificado; no debe usarse para inferir el tamano del modelo ni los requisitos de VRAM.
- La licencia Mistral 5 Ecosystem Open-Weight impone restricciones de uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- El checkpoint es una variante `uncensored`: puede generar contenido sensible o no filtrado, con mayor riesgo en aplicaciones orientadas al publico.
- No se documentan idiomas soportados ni longitud de contexto; no hay garantias de cobertura multilingue.
- El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del rendimiento del borrador.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Modelo principal 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Fine-tune sin censura: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp/blob/main/LICENSE.md
