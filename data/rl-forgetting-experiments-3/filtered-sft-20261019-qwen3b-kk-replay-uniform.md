# RL-Forgetting-Experiments-3/filtered-sft-20261019-qwen3b-kk-replay-uniform

## Resumen

Este repositorio no es un modelo de lenguaje empaquetado para uso general, sino un artefacto de investigacion: la entrega incremental de un experimento de *filtered SFT* (ajuste supervisado con filtrado de datos) sobre derivados de Qwen2.5-3B y Llama 3.2-3B. Lo publica el colectivo RL-Forgetting-Experiments-3 con el objetivo de estudiar el olvido catastrofico durante el ajuste fino supervisado y evaluar estrategias de mitigacion, en este caso concreta la variante `kk-replay-uniform` (replay uniforme de datos). El nombre del repositorio indica que se trata de una rama concreta de un diseno experimental de 15 brazos o configuraciones.

El contenido incluye checkpoints intermedios bajo `runs/checkpoints/step_N/model` y modelos finales bajo `runs/final`, por lo que debe cargarse indicando la subcarpeta correspondiente. El repositorio ocupa 123,4 GB, un tamano desproporcionado para un modelo de 3B en precision completa, lo que sugiere que acumula multiples checkpoints del experimento. La model card advierte explicitamente de que las ejecuciones incompletas no deben tratarse como estudios cerrados y remite a un `delivery_manifest.json` para verificar unidades subidas y hashes.

La relevancia es metodologica mas que de producto: sirve como material reproducible para investigadores que estudian olvido durante SFT y como ejemplo de practicas de entrega de artefactos experimentales. No hay informacion publicada sobre pipeline, idiomas o resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivados de Qwen2.5-3B y Llama 3.2-3B; arquitectura exacta por checkpoint no disponible) |
| Parametros totales | 3B (modelos base de 3 mil millones de parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | other (hereda Qwen Research License Agreement o Llama 3.2 Community License segun el modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos son derivados de dos familias base de 3B: Qwen2.5-3B y Llama 3.2-3B. La model card no detalla la arquitectura interna de cada checkpoint, aunque ambos son transformers densos de 3 mil millones de parametros con sus respectivas configuraciones upstream.

El entrenamiento consiste en SFT filtrado (filtered SFT) dentro de un experimento de 15 brazos orientado al estudio del olvido de capacidades. La variante `kk-replay-uniform` aplica replay uniforme de datos, presumiblemente mezclando ejemplos de la distribucion original para mitigar el olvido catastrofico durante el ajuste. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La entrega es incremental y puede contener ejecuciones incompletas; el autor remite al `delivery_manifest.json` del dataset para verificar que unidades estan completas y sus hashes. Los checkpoints se organizan por paso (`step_N`) y los modelos finales en `runs/final`.

## Capacidades

- Generacion de texto y ajuste supervisado sobre capacidades heredadas de Qwen2.5-3B y Llama 3.2-3B; el alcance exacto por checkpoint no esta documentado.
- No se documenta soporte de tool calling, function calling ni modo de agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documenta vision, audio ni otras modalidades.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Uso previsto principal: investigacion sobre olvido catastrofico y evaluacion de estrategias de replay en SFT.

## Casos de uso

- Estudio de olvido catastrofico: comparar los checkpoints `step_N` con el modelo base para medir la degradacion de capacidades a lo largo del entrenamiento y cuantificar el efecto del replay uniforme.
- Reproduccion de experimentos: cargar las subcarpetas de `runs/final` y `runs/checkpoints/` para replicar las condiciones del brazo `kk-replay-uniform` dentro del diseno de 15 brazos.
- Analisis de estrategias de mitigacion: usar esta variante como referencia frente a otras ramas del mismo experimento para evaluar si el replay uniforme reduce el olvido en tareas retenidas.
- Auditoria de artefactos de investigacion: verificar hashes y unidades de entrega con `delivery_manifest.json` antes de reutilizar checkpoints en estudios propios.
- Punto de partida para ajuste posterior: emplear un checkpoint final como inicializacion en experimentos de SFT o RL siempre que se respeten las licencias upstream.
- Docencia y formacion: ilustrar en cursos de aprendizaje automatico como se estructura una entrega experimental con checkpoints intermedios y modelos finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 3B en fp16 requiere aproximadamente 6-7 GB de pesos mas overhead de activaciones y cache KV; en 8 bits alrededor de 3-4 GB; en 4 bits alrededor de 2-3 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; RTX 4090 o RTX 3090 suficientes para inferencia de un unico checkpoint de 3B en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits y 6 GB o mas en 4 bits.
- Despliegue: vLLM, TGI, llama.cpp u Ollama para el checkpoint concreto; hay que apuntar a la subcarpeta correcta (`runs/final` o `runs/checkpoints/step_N/model`), no a la raiz del repositorio.
- Latencia y throughput: no disponibles. El repositorio de 123,4 GB incluye multiples checkpoints, por lo que la descarga completa es costosa; conviene descargar solo la subcarpeta necesaria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (filtered-sft qwen3b kk-replay-uniform) | 3B | no disponible | other (hereda upstream) | Hugging Face, repo de 123,4 GB con multiples checkpoints |
| Qwen2.5-3B (base/instruct) | 3B | hasta 32K segun variante upstream | Qwen Research License / Apache 2.0 segun variante | Hugging Face, ampliamente soportado |
| Llama 3.2-3B-Instruct | 3B | 128K segun model card upstream | Llama 3.2 Community License | Hugging Face, ecosistema amplio |

No se dispone de datos de rendimiento de este repositorio que permitan una comparacion cuantitativa con los modelos base.

## Limitaciones y advertencias

- La model card advierte de que las ejecuciones incompletas no deben tratarse como estudios cerrados; verificar `delivery_manifest.json` antes de usar cualquier checkpoint.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad; no debe usarse en produccion sin evaluacion propia.
- El repositorio mezcla derivados de Qwen y de Llama con licencias distintas; cada checkpoint hereda la licencia de su modelo base y no se conceden derechos adicionales.
- La licencia figura como `other`; el uso comercial queda sujeto a los terminos upstream (Qwen Research License Agreement o Llama 3.2 Community License y Acceptable Use Policy).
- El tamano del repositorio (123,4 GB) y la estructura por subcarpetas complican el despliegue directo; es facil cargar el checkpoint equivocado.
- No se documentan idiomas soportados ni longitud de contexto; asumir los valores del modelo base solo tras verificar la configuracion de cada checkpoint.
- El ajuste SFT filtrado puede haber degradado capacidades del modelo base (objeto mismo del experimento); conviene medir el olvido antes de reutilizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RL-Forgetting-Experiments-3/filtered-sft-20261019-qwen3b-kk-replay-uniform
- Licencia Llama 3.2 y politica de uso aceptable: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo base Llama 3.2-3B-Instruct: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
