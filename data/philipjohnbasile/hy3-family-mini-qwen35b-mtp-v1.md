# philipjohnbasile/hy3-family-mini-qwen35b-mtp-v1

## Resumen

hy3-family-mini-qwen35b-mtp-v1 es un artefacto de cuantizacion y ablacion publicado por Wisp Science Lab (bajo la cuenta de Hugging Face philipjohnbasile) a partir del modelo base Qwen/Qwen3.6-35B-A3B. Se trata de una variante de 4 bits en formato MLX para Apple Silicon que incorpora una cabeza MTP (Multi-Token Prediction, tambien llamada NextN) procedente de la conversion limpia mlx-community/Qwen3.6-35B-A3B-MTP-4bit, pensada para decodificacion autoespeculativa. El tronco parte de mlx-community/Qwen3.6-35B-A3B-4bit con un ajuste LoRA filtrado por verificador (val 0.639, 8/10 en pruebas de estres ejecutadas) que el autor documenta en su modelo hermano autoregresivo.

El modelo hereda la arquitectura Mixture-of-Experts del Qwen3.6-35B-A3B, con un total de 35.000 millones de parametros de los que solo una fraccion se activa por token, lo que reduce el coste de inferencia frente a un denso equivalente. El interes practico de esta ficha concreta es limitado: el propio autor indica que la verificacion en tiempo de ejecucion de la cabeza MTP esta pendiente y que el checkpoint no ha sido cualificado de extremo a extremo tras la publicacion del soporte de backend en MTPLX 2.1.0. Para inferencia real recomienda usar el hermano autoregresivo hy3-family-mini-qwen35b-v1.

La relevancia de este artefacto es, por tanto, de investigacion: documenta un injerto de cabeza MTP sobre un tronco cuantizado a 4 bits y sirve como material de referencia para quien quiera reproducir o auditar la decodificacion especulativa en MLX. No es un modelo recomendado para produccion en su estado actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.6-35B-A3B) con cabeza MTP/NextN injertada; runtime MLX |
| Parametros totales | 35B (segun nombre y modelo base Qwen3.6-35B-A3B; recuento no verificado) |
| Parametros activos | No disponible (MoE; el modelo base declara A3B, es decir, aproximadamente 3B activos por token) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (tronco mlx-community 4-bit y cabeza MTP 4-bit) |
| Idiomas soportados | Ingles (tag `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); 19,98 GB (18,61 GiB) de ficheros `.safetensors` en la raiz; tamano de repo 21,7 GB |

## Arquitectura y entrenamiento

El tronco es el Qwen3.6-35B-A3B en su conversion MLX de 4 bits, una arquitectura Mixture-of-Experts en la que solo se activa un subconjunto de expertos por token (el sufijo A3B del nombre indica del orden de 3.000 millones de parametros activos). Sobre ese tronco, Wisp Science Lab aplico un ajuste LoRA filtrado por verificador cuyo resultado reporta como val 0.639 y 8/10 en pruebas de estres ejecutadas; los detalles del dataset de ese ajuste no se especifican en la model card. No se fusionaron adaptadores de dominio privado en este build.

La innovacion tecnica del artefacto es el injerto de la cabeza MTP (`mtp.*`), tomada de mlx-community/Qwen3.6-35B-A3B-MTP-4bit, para habilitar decodificacion autoespeculativa: la cabeza propone varios tokens candidatos y el modelo principal los verifica en paralelo. El autor advierte explicitamente de que la presencia de la cabeza y su reconocimiento por el backend no demuestran tokens aceptados ni aceleracion. El script de injerto y los recibos de ejecucion estan publicados en el repositorio GitHub hy3-demolition-mlx. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6-35B-A3B; no se detallan capacidades especificas en la model card.
- Decodificacion autoespeculativa mediante cabeza MTP/NextN, en estado pendiente de verificacion en tiempo de ejecucion.
- Ejecucion en Apple Silicon a traves de MLX.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre decodificacion especulativa en MLX: el artefacto permite estudiar el injerto de cabezas MTP sobre troncos cuantizados a 4 bits, comparando tasas de aceptacion de tokens y aceleracion frente al hermano autoregresivo, una vez implementada la verificacion.
- Auditoria de artefactos de cuantizacion: los recibos del repositorio hy3-demolition-mlx documentan el proceso de injerto y el ajuste LoRA, lo que sirve para reproducir o revisar la metodologia en un entorno de laboratorio.
- Experimentos academicos en Apple Silicon: al estar en formato MLX y 4 bits, puede cargarse en equipos con memoria unificada de gama alta para pruebas de inferencia local en un entorno controlado, siempre que se asuma que la ruta MTP no esta cualificada.
- Linea base para comparativas de cuantizacion: permite medir el impacto del ajuste LoRA filtrado por verificador (val 0.639) frente al tronco original de mlx-community en tareas de evaluacion en ingles.
- Desarrollo de herramientas de runtime: quien trabaje en MTPLX o en backends MLX puede usar este checkpoint como caso de prueba para el reconocimiento y la carga de pesos `qwen3_5_mtp`, dado que el fallo historico de carga esta documentado.
- Referencia para despliegues en produccion: no recomendado; el autor indica que la ruta documentada de inferencia es el hermano autoregresivo hy3-family-mini-qwen35b-v1, por lo que este artefacto solo deberia emplearse como material de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del ajuste LoRA del tronco (val 0.639, 8/10 en pruebas de estres ejecutadas) y advierte de que la aceleracion por MTP no esta verificada.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que los 19,98 GB (18,61 GiB) de ficheros safetensors son un total de tamano de fichero, no el pico de RAM. No se proporciona una estimacion de pico de memoria.
- Entorno objetivo: Apple Silicon con MLX (tags `mlx`, `apple-silicon`); no se mencionan rutas CUDA.
- GPU recomendadas: no disponible; por el formato MLX, el despliegue previsto es en Mac con memoria unificada, no en GPU NVIDIA.
- Cabe en GPU de consumo: no disponible para NVIDIA; en Apple Silicon depende de la memoria unificada del equipo, dato no especificado.
- Opciones de despliegue: runtime MLX; el autor menciona MTPLX 2.1.0 como backend que incorpora soporte Qwen y Hy3. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; el autor advierte de que la aceleracion por MTP no esta demostrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| hy3-family-mini-qwen35b-mtp-v1 | 35B totales (MoE) | No disponible | MLX safetensors 4-bit | Apache-2.0 | Verificacion MTP pendiente |
| hy3-family-mini-qwen35b-v1 (hermano AR) | 35B totales (MoE) | No disponible | MLX safetensors 4-bit | Apache-2.0 | Ruta de inferencia documentada |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | No disponible | safetensors | Apache-2.0 | Modelo upstream |
| mlx-community/Qwen3.6-35B-A3B-MTP-4bit | 35B totales (MoE) | No disponible | MLX 4-bit | Apache-2.0 (heredada) | Fuente de la cabeza MTP |

## Limitaciones y advertencias

- La verificacion en tiempo de ejecucion de la cabeza MTP esta pendiente; el checkpoint no ha sido cualificado de extremo a extremo tras MTPLX 2.1.0.
- La presencia de pesos MTP y su reconocimiento por el backend no garantizan tokens aceptados ni aceleracion.
- El fallo historico de carga (`Model type qwen3_5_mtp not supported`) describe la release probada en su momento, no necesariamente las versiones actuales.
- El mantenimiento activo del injerto MTP ha finalizado; el checkpoint queda como material de investigacion.
- Idioma limitado a ingles (`language: en`); no se declara soporte multilingue.
- Longitud de contexto no documentada en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la model card; deben asumirse los del modelo base Qwen3.6-35B-A3B.
- Licencia Apache-2.0, permisiva para uso comercial, pero los terminos del modelo upstream siguen aplicando.
- Para produccion, el propio autor recomienda el hermano autoregresivo hy3-family-mini-qwen35b-v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-mtp-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Hermano autoregresivo: https://huggingface.co/philipjohnbasile/hy3-family-mini-qwen35b-v1
- Guia del modelo (Space): https://huggingface.co/spaces/philipjohnbasile/local-ai-guide
- Repositorio de injerto y recibos: https://github.com/PhilipJohnBasile/hy3-demolition-mlx
- Release de MTPLX 2.1.0: https://github.com/youssofal/MTPLX/pull/142
- Wisp Science Lab: https://wisp.science/
- Registro de modelos: https://wisp.science/models/
- Perfil del autor: https://huggingface.co/philipjohnbasile
