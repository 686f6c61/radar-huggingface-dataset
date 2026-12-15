# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix es una version cuantizada de GLM-4.7-Flash (desarrollado por zai-org) preparada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent. El modelo emplea una arquitectura MoE ligera (etiquetada como `glm4_moe_lite`) con atencion multi-cabeza latente (MLA) y se distribuye en formato safetensors con cuantizacion block floating point de 4 bits (`bfloat4_b`) en las capas MLA, MLP densas, ruteadas y compartidas, manteniendo el resto en bf16/float32.

El paquete pesa 17,764 GB empaquetado (frente a los 62,5 GB del repositorio completo) y esta pensado para el stack `tt-metal`/`ttnn`/`tt-forge` de Tenstorrent, con scripts de empaquetado y verificacion propios. La divergencia media KL respecto a BF16 es de 0,093059 sobre 16.288 posiciones de texto en ingles y coreano.

Es relevante porque ofrece una via practica para desplegar un modelo MoE de gran tamano en hardware acelerador no-GPU con un factor de compresion notable, aunque el soporte en Blackhole (TT-QuietBox 2) aun no cuenta con resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE ligera (`glm4_moe_lite`) con MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en MLA, MLP densas, ruteadas y compartidas; bf16/float32 en el resto |
| Idiomas soportados | en, zh |
| Licencia | MIT (pesos); Apache-2.0 para `pack_tensix.py` y `verify_grid.py` |
| Formato de pesos | safetensors (carpeta `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura MoE ligera con atencion multi-cabeza latente (MLA), segun la etiqueta `glm4_moe_lite` y la estructura descrita en el README (47 capas decoder, con proyecciones `q_b_proj` y `kv_a_proj_with_mqa`). Xylolabs aplica cuantizacion block floating point de 4 bits (`bfloat4_b`) sobre las proyecciones MLA, las MLP densas y las MLP ruteadas y compartidas, dejando el resto de tensores en bf16 o float32. El empaquetado requiere reordenar las filas de `q_b_proj` (primeras 192 filas fijas, ultimas 64 permutadas en pares par/impar) y de `kv_a_proj_with_mqa` (primeras 512 filas fijas, ultimas 64 con la misma permutacion), lo que condiciona la implementacion del sufijo rotatorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La cuantizacion se evalua mediante divergencia KL media frente a BF16 sobre 16.288 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat, con un valor de 0,093059.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (heredados del modelo base GLM-4.7-Flash; no se detallan en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y zh segun la model card.
- Capacidad especial: cuantizacion BFP4 optimizada para NPU Tensix de Tenstorrent.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado especificamente para el stack `tt-metal`/`ttnn`/`tt-forge`, por lo que es adecuado para entornos con NPU Tensix (Wormhole, Blackhole) donde no se dispone de GPU.
- Inferencia de un MoE grande con presupuesto de memoria reducido: la cuantizacion BFP4 reduce el peso empaquetado a 17,764 GB, lo que permite cargar el modelo en nodos con memoria limitada.
- Evaluacion de calidad de cuantizacion: la metrica KL a BF16 (0,093059) permite comparar esta variante con otras cuantizaciones antes de decidir su uso en produccion.
- Generacion de texto en ingles y chino: el modelo declara soporte para ambos idiomas, por lo que sirve para tareas de generacion y chat en esos idiomas.
- Investigacion en block floating point: el paquete incluye scripts `pack_tensix.py` y `verify_grid.py` que sirven como referencia reproducible para estudiar el impacto de BFP4 en un MoE con MLA.
- Integracion en pipelines de Transformers: la model card indica que el quickstart del decoder requiere Transformers 5.22.2 o superior, lo que permite integrar el modelo en flujos existentes basados en esa libreria.
- Prototipado en TT-QuietBox 2: aunque no hay resultados headline en Blackhole, el modelo puede usarse para pruebas exploratorias en esa plataforma segun el README.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL media frente a BF16 (0,093059) sobre 16.288 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. El README indica que no hay resultados headline en Tenstorrent Blackhole (TT-QuietBox 2) y remite a `BENCHMARKS.md` para el detalle completo.

## Requisitos de hardware

- VRAM equivalente: 17,764 GB empaquetado en BFP4; el repositorio completo ocupa 62,5 GB.
- GPU recomendadas: no aplica directamente, el modelo esta orientado a NPU Tensix de Tenstorrent (Wormhole, Blackhole).
- Compatibilidad con GPU consumer: no disponible; el formato `bfloat4_b` y el reordenamiento de pesos estan pensados para el stack `tt-metal`/`ttnn`.
- Opciones de despliegue: `tt-metal`, `ttnn`, `tt-forge`; el quickstart del decoder usa Transformers 5.22.2 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Requiere ejecutar `pack_tensix.py` y `verify_grid.py` antes de la carga, y reordenar `q_b_proj` y `kv_a_proj_with_mqa` en las 47 capas decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix (este) | no disponible (MoE ligera) | no disponible | MIT | Hugging Face, 141 descargas |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | MIT | Hugging Face (modelo base) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se declaran otros idiomas.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,093059 respecto a BF16, lo que puede degradar tareas sensibles a precision.
- El reordenamiento obligatorio de filas en `q_b_proj` y `kv_a_proj_with_mqa` (pares par/impar en el sufijo rotatorio) exige que cualquier implementacion del sufijo rotatorio sea coherente con ese orden; un error de integracion produce resultados incorrectos.
- No hay resultados headline en Blackhole (TT-QuietBox 2), por lo que el rendimiento en esa plataforma no esta validado.
- El modelo esta atado al stack `tt-metal`/`ttnn`/`tt-forge`; no se documenta compatibilidad con runtimes GPU convencionales.
- Requiere Transformers 5.22.2 o superior para el quickstart del decoder.
- No es un proyecto oficial de Tenstorrent: es un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; deben asumirse los del modelo base GLM-4.7-Flash.
- La licencia MIT de los pesos permite uso comercial, pero los scripts `pack_tensix.py` y `verify_grid.py` estan bajo Apache-2.0 y el archivo `NOTICE` identifica la revision fuente y los cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
