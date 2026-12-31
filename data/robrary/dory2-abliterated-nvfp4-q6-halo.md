# robrary/dory2-abliterated-nvfp4-q6-halo

## Resumen

Dory2-abliterated-nvfp4-q6-halo es una conversion pre-cuantizada del checkpoint BF16 abliterado de NVIDIA Nemotron Labs Dory2.0 4B, publicada por el usuario robrary para su uso con el runtime braid-halo sobre GPUs AMD Strix Halo (Ryzen AI MAX+ 395, gfx1151). El modelo parte de javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated, que a su vez deriva de nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un modelo de 4.000 millones de parametros orientado a generacion de texto.

La relevancia de esta variante es el empaquetado para hardware AMD de memoria unificada: combina capas NVFP4_G16, capas Q6A16_G32 y una tabla de embeddings BF16 mapeada en host (768 MiB), lo que reduce el peso total del repositorio a 3,2 GB. Segun la propia model card, se trata de una compilacion de archivo o preparacion, convertida en macOS de forma offline y aun no validada en GPU; no se han ejecutado la puerta de calidad ni mediciones de rendimiento sobre estos pesos abliterados.

La abliteracion upstream elimina los rechazos del modelo, lo que cambia de forma sustancial su perfil de seguridad. La licencia declarada es OpenMDW 1.1, heredada del checkpoint original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base Nemotron Dory2.0, segun el checkpoint de origen) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (referencia de configuracion: 3,99 GiB de GTT a contexto de 32K) |
| Tipos de cuantizacion | NVFP4_G16, Q6A16_G32 y BF16 (embeddings y escalas/normas); 1.175 tensores en total |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (`dory2_ms.safetensors`, 2,196 GiB) + `dory2.embed.bf16` (768 MiB) |

## Arquitectura y entrenamiento

No hay informacion detallada en la documentacion proporcionada sobre la arquitectura interna, los datos de entrenamiento, ni el uso de RLHF o DPO. Lo unico que puede afirmarse con rigor es lo que decribe la model card de esta variante: el checkpoint de origen es un modelo de generacion de texto de 4B parametros de NVIDIA Nemotron Labs, y el proceso de abliteracion afecto unicamente a 52 matrices escritoras del residual stream (`out_proj`, `o_proj`, `down_proj`), mientras que los 722 tensores restantes son copias bit a bit del checkpoint BF16 de NVIDIA.

La conversion la realizo el autor de forma offline en macOS con `tools/convert_dory2.py`, aplicando el mapa de sensibilidad `quantization_allocation.json` del checkpoint nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4. Las matrices afectadas por la abliteracion caen en el estrato Q6A16_G32 del mapa, no en el estrato NVFP4. Ademas, se precalculan las 10 tablas de condicionamiento de bucle `(L, k)`, que sustentan los modos de decodificacion `L=1/2/4` del runtime braid-halo. El reparto final de tensores es: 161 tensores NVFP4_G16, 120 tensores Q6A16_G32 y 284 tensores BF16 (incluyendo pesos, escalas, normas y tablas).

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas: no se detallan los idiomas soportados, por lo que solo puede asumirse el comportamiento del checkpoint base.
- Razonamiento de multiples pasos: el checkpoint de origen declara modos directo y de pensamiento (el autor menciona que los rechazos son mas fuerte en modo directo y mas debiles en modo pensamiento, lo que implica soporte para un modo de pensamiento con marcas think).
- Procesamiento de contexto largo: la configuracion apunta a 32K tokens con 3,99 GiB de memoria unificada reservada para esto.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Capacidades de agente y multi-step reasoning: no disponible.
- Vision o audio: no disponible.
- Recomendacion de seguridad: la model card indica que el modelo no debe exponerse directamente a terceros sin autenticacion y filtros de salida propios.

## Casos de uso

- Generacion de texto en local en placas AMD Strix Halo (Ryzen AI MAX+ 395): es el caso principal, porque el repositorio esta construido especificamente para el runtime braid-halo y la GPU gfx1151. Se usaria ejecutando el servidor con los archivos en `models/dory2-ms/`.
- Despliegue en entornos con memoria unificada limitada (convertible, mini-PC): con 3,2 GB de pesos y 3,99 GiB de GTT a 32K de contexto, cabe junto con el resto de procesos en placas de 64-128 GB.
- Sustitucion de modelos mas pesados en prototipado rapido de aplicaciones de chat: el modelo de 4B ofrece latencia baja en decodificacion (si se confirman las cifras de hasta 81,9 tok/s en L=1) para pruebas de prompt y evaluacion de interacciones.
- Generacion de texto sin censura filtrada para investigacion (por ejemplo, experimentos sobre robustez o red-teaming de sistemas): el abliterado retira rechazos, lo que sirve para generar muestras adversarias controladas, siempre que se aplique filtrado en la salida.
- Fine-tuning posterior sobre el checkpoint BF16 abliterado (no sobre esta variante cuantizada): el repositorio referencia el checkpoint BF16 de origen, que es el adecuado para reentrenamiento o fusion antes de recuantizar.
- Despliegue en un pipeline de inferencia local con diccionario de embeddings en host (llama.cpp u otro runtime compatible con safetensors): la arquitectura de archivo separado (`dory2.embed.bf16`) permite mapear los embeddings en RAM del anfitrion y reservar la VRAM/GTT para los bloques del transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado la evaluacion de calidad (`eval_dory2.py`) ni mediciones de tok/s sobre estos pesos abliterados; las cifras que aparecen (81,9 / 59,1 / 36,9 tok/s en L=1/2/4, 604 ms de carga en frio, 3,99 GiB de GTT a 32K de contexto) corresponden al repositorio hermano `robrary/dory2-4b-nvfp4-q6-halo` y se heredan como expectativa no medida.

## Requisitos de hardware

- VRAM/GTT estimada: unos 3,2 GB de pesos en disco (2,196 GiB de safetensors + 768 MiB de embeddings BF16), con 3,99 GiB de GTT declarados a contexto de 32K en la configuracion objetivo.
- GPU recomendadas: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con runtime braid-halo. Otras GPUs no estan validadas en la documentacion.
- Cabe en GPU de consumo: si, en placas Strix Halo de memoria unificada; no se documenta compatibilidad con GPUs NVIDIA o AMD discretas de consumo.
- Opciones de despliegue: braid-halo (catalogo `src/catalog.rs`), carga manual colocando los archivos en `models/dory2-ms/`; el runtime admite `dory2_nvfp4_q6.safetensors`, `dory2_ms.safetensors`, `dory2_q6.safetensors`, `dory2_hp.safetensors` o `dory2_bf16.safetensors` junto con `dory2.embed.bf16` y `tokenizer.json`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: aunque no hay mediciones en este repositorio, el autor espera que el rendimiento sea identico al del modelo sin abliterar por compartir huella y arquitectura; las cifras de referencia (no verificadas) son 81,9 / 59,1 / 36,9 tok/s en L=1/2/4 y 604 ms de carga en frio.
- Integracion: el catalogo de braid-halo tiene fijado el repo `robrary/dory2-4b-nvfp4-q6-halo` para el perfil `ms` de `dory2`, por lo que este repositorio no se descargara automaticamente sin un cambio en el catalogo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robrary/dory2-abliterated-nvfp4-q6-halo (este) | 4B (nominal) | 32K | NVFP4_G16 / Q6A16_G32 / BF16 | OpenMDW 1.1 | Repo de archivo, no integrado en catalogo |
| robrary/dory2-4b-nvfp4-q6-halo | 4B (nominal) | 32K | NVFP4_G16 / Q6A16_G32 / BF16 | no disponible | Activo en el catalogo de braid-halo |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B (nominal) | no disponible | BF16 | OpenMDW 1.1 (segun cadena de derivacion) | Repositorio NVIDIA en Hugging Face |
| javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated | 4B (nominal) | no disponible | BF16 | no disponible | Repositorio de usuario en Hugging Face |

## Limitaciones y advertencias

- Estado no validado: la model card califica el repositorio como "Archival / preparation build — not yet qualified on GPU". No hay evaluacion de calidad ni de rendimiento sobre estos pesos.
- Abliteracion: se han eliminado los rechazos del modelo (fuertemente en modo directo, mas debilmente en modo pensamiento). No es adecuado para exponerlo sin autenticacion y filtrado propio.
- Contexto y memoria: el 32K de contexto es una referencia de configuracion no medida; no hay pruebas de degradacion en contextos largos.
- Idioma: no se especifican idiomas soportados, por lo que no hay garantia mas alla del checkpoint de origen.
- Licencia: OpenMDW 1.1, con las condiciones de la cadena de derivacion de NVIDIA. Se recomienda revisar los terminos antes de uso comercial.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, creado el 2026-12-30; no hay evidencia de uso en produccion ni de mantenimiento.
- Integracion: al no estar en el catalogo de braid-halo, la ejecucion requiere carga manual o modificacion del codigo del servidor.
- Seguridad de pesos: el archivo se convirtio en macOS de forma offline; no hay verificacion de hashes ni validacion cruzada descrita.

## Enlaces

- Hugging Face: https://huggingface.co/robrary/dory2-abliterated-nvfp4-q6-halo
- Modelo base abliterado: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Referencia de cuantizacion (mapa de asignacion): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4
- Repositorio hermano (mismo formato, sin abliterar): https://huggingface.co/robrary/dory2-4b-nvfp4-q6-halo
- Runtime de destino (braid-halo): https://github.com/robertefreeman/braid-halo
