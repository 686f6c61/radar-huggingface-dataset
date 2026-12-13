# philipjohnbasile/hy3-demolition-mlx-lite-v1-mtp

## Resumen

hy3-demolition-mlx-lite-v1-mtp es un artefacto experimental de cuantizacion y ablacion publicado por Wisp Science Lab (autor philipjohnbasile) a partir del modelo Hy3 de Tencent. Se trata de la variante con cabeza de prediccion multi-token (MTP, Multi-Token Prediction) del denominado trunk "lite-v1": un modelo Hy3 podado y fusionado al que se le ha vuelto a injertar el sidecar NextN de Hy3 (`num_nextn_predict_layers=1`, 192 expertos) para experimentos de decodificacion autoespeculativa sobre el runtime MTPLX. El checkpoint esta empaquetado en formato MLX (safetensors) y orientado a Apple Silicon.

El modelo declara 295.033.528.320 parametros totales en sus safetensors, con un tamano de repositorio de 112,6 GB y cuantizacion de 2 bits. La arquitectura es un transformer de tipo mixture-of-experts (MoE) con dimension oculta de 4096, heredada del modelo base tencent/Hy3. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia es acotada y de caracter experimental: el propio autor advierte de que el comportamiento MTP de extremo a extremo no esta verificado y de que el checkpoint no esta cualificado para produccion. El camino de generacion documentado y recomendado es el modelo hermano AR (hy3-demolition-mlx-lite-v1), no esta variante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con sidecar NextN de prediccion multi-token (MTP) |
| Parametros totales | 295.033.528.320 (295 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy3, un transformer de tipo mixture-of-experts. El artefacto aqui descrito es un "trunk" fusionado y podado (lite-v1) al que se le ha vuelto a injertar el sidecar `mtp.*` del checkpoint base. La cabeza MTP consume el estado oculto final del trunk (hidden_size 4096, sin cambios por la poda) y ejecuta su propio MoE sobre el numero global de expertos (192). Segun la model card, el injerto es directo: no requiere re-curado ni re-poda del trunk. El script de injerto y las comprobaciones (`mtplx inspect`) estan publicados en el repositorio GitHub del autor.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. La innovacion tecnica destacable es la decodificacion autoespeculativa mediante prediccion multi-token (MTP), pensada para acelerar la generacion en el runtime MTPLX con verificacion por lotes. El autor senala que el bucle autoespeculativo nativo de mlx-lm es aproximadamente 4,7 veces mas lento que la generacion autorregresiva (AR) medida, por lo que el backend MTPLX es el objetivo real de este trabajo.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, orientado a conversacional).
- Razonamiento de multiples pasos y uso en flujos de agente, segun lo heredado del modelo base lite-v1 (enfoque "agent" declarado).
- Decodificacion autoespeculativa mediante MTP, condicionada al backend MTPLX (sin verificar de extremo a extremo).
- Soporte multilingue limitado: solo ingles declarado.
- No ejecuta herramientas (tool execution): la model card indica explicitamente "no tool execution".
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Experimentacion con decodificacion especulativa: investigadores pueden usar este checkpoint para validar el injerto del sidecar MTP y medir aceleraciones frente al modelo AR hermano en el runtime MTPLX.
- Investigacion de cuantizacion a 2 bits en Apple Silicon: sirve para estudiar la degradacion de calidad y el comportamiento de un MoE de gran tamano cuantizado agresivamente en hardware de memoria unificada.
- Reproduccion de ablaciones: el repositorio de GitHub incluye scripts y recibos (`mtplx inspect`) que permiten reproducir el proceso de injerto y comparar variantes.
- Estudio de la viabilidad de servir modelos de ~295 mil millones de parametros en equipos de memoria reducida, apoyandose en las mediciones del paginador SSD del proyecto fuente (aunque estas corresponden a la ruta AR, no a esta variante MTP).
- Base para desarrollo de tooling de inferencia MLX: desarrolladores del ecosistema mlx-lm pueden usar el artefacto como caso de prueba de contratos de carga y compatibilidad de backends.
- Evaluacion comparativa de arquitecturas MoE con cabezas MTP frente a alternativas AR, en entornos de laboratorio y no de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el artefacto no ha sido evaluado de forma independiente en el repositorio. El unico dato de rendimiento mencionado es que el bucle autoespeculativo de mlx-lm resulta aproximadamente 4,7 veces mas lento que la generacion AR (medicion del autor), lo que motiva el uso del backend MTPLX.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 112,57 GB en safetensors a 2 bits; la memoria en tiempo de ejecucion sera igual o superior y no se especifica el pico real.
- Hardware objetivo: Apple Silicon con memoria unificada, dado el formato MLX.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este artefacto, que es especifico de MLX.
- Viabilidad en equipos de consumo: el proyecto fuente documenta un experimento de viabilidad en 64 GB de memoria para la ruta AR; no se ha cualificado esta variante MTP en maquinas de menor memoria.
- Despliegue: requiere una implementacion compatible de Hy3 y el contrato de runtime MTPLX. No hay cualificacion registrada para LM Studio ni Ollama. El backend MTPLX 2.1.0 incorpora el soporte de MTP para Hy3 y Qwen segun el registro de envio upstream.
- Latencia y throughput: no disponibles; no se establece ninguna aceleracion MTP de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hy3-demolition-mlx-lite-v1-mtp (este) | 295 mil millones | no disponible | apache-2.0 | Hugging Face, formato MLX | Variante MTP experimental, sin verificar |
| hy3-demolition-mlx-lite-v1 (hermano AR) | no disponible | no disponible | apache-2.0 | Hugging Face, formato MLX | Ruta de generacion documentada y recomendada |
| tencent/Hy3 (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo upstream del que derivan ambos |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No funciona como MTP en mlx_lm estandar: la ruta rapida exige el backend MTPLX; el bucle autoespeculativo nativo de mlx-lm es aproximadamente 4,7 veces mas lento que AR.
- Comportamiento MTP sin verificar de extremo a extremo: el reconocimiento es estructural (`mtplx inspect`), no una ejecucion real; la carga, la concordancia de salidas y el rendimiento siguen pendientes de comprobacion conjunta.
- Hereda todas las limitaciones del modelo base lite-v1: MoE cuantizado a 2 bits, enfoque en ingles y agentes, y ausencia de ejecucion de herramientas.
- Solo ingles declarado; sin soporte multilingue documentado.
- Sin evaluacion independiente publicada; riesgo de alucinacion y sesgos no cuantificados en la informacion disponible.
- No cualificado para LM Studio ni Ollama; el uso en produccion no esta respaldado por el autor.
- Las mediciones de streaming y paginador SSD del proyecto fuente corresponden a la ruta AR y no cualifican esta variante MTP.
- Licencia Apache 2.0, pero los terminos de la licencia upstream de tencent/Hy3 tambien aplican a los pesos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/hy3-demolition-mlx-lite-v1-mtp
- Modelo base upstream: https://huggingface.co/tencent/Hy3
- Modelo hermano AR (lite-v1): https://huggingface.co/philipjohnbasile/hy3-demolition-mlx-lite-v1
- Repositorio GitHub del proyecto: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- Script de injerto MTP: https://github.com/PhilipJohnBasile/hy3-demolition-mlx/blob/main/scripts/38_mtp_sidecar_graft.py
- Experimento de viabilidad en 64 GB: https://github.com/PhilipJohnBasile/hy3-demolition-mlx/blob/main/docs/64gb-feasibility.md
- PR de envio del backend MTPLX: https://github.com/youssofal/MTPLX/pull/142
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/1211
- Guia del modelo (Space): https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Perfil del autor: https://huggingface.co/philipjohnbasile
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
