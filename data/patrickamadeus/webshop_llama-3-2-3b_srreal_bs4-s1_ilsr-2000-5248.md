# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.2000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.2000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 2.000 de un calendario de 5.248 pasos, dentro de un experimento identificado como `srrws_s1`, brazo `SRreal`, en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas tipo WebShop (entornos de compra simulada), aunque la model card no lo confirma explicitamente.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: 3.606.752.256 parametros en formato safetensors, licencia llama3.2 y un repositorio de 7,2 GB que incluye los pesos y una carpeta `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git. No se publican datos de rendimiento, idiomas soportados ni pipeline de uso.

Su relevancia es fundamentalmente como artefacto de investigacion reproducible: permite inspeccionar un estado intermedio de un proceso de ajuste fino sobre un modelo base conocido, con trazabilidad de configuracion. No esta pensado como modelo de produccion ni cuenta con validacion externa (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct; sin detalles adicionales en la model card) |
| Parametros totales | 3.606.752.256 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero la model card no lo confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atencion por grupos (GQA) y 3.6 mil millones de parametros. La model card no describe cambios arquitectonicos: se trata de un ajuste fino sobre el modelo base, por lo que la arquitectura subyacente se mantiene.

El entrenamiento se realizo en un calendario de 5.248 pasos con tamano de batch 4 y semilla 1 (indicado por `bs4-s1` en el nombre), dentro del brazo `SRreal` del experimento `srrws_s1`. El checkpoint publicado corresponde al paso 2.000, es decir, aproximadamente el 38 % del calendario total. La carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El nombre del modelo apunta a un entorno WebShop, pero no hay confirmacion en la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad potencial de seguir instrucciones (el modelo base es la variante Instruct).
- No se documentan capacidades especificas adicionales del fine-tune.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino: el checkpoint permite estudiar la evolucion del modelo en el paso 2.000 frente a otros checkpoints del mismo calendario, util para analizar dinamicas de entrenamiento.
- Reproducibilidad experimental: la carpeta `resume/` con configuracion, hashes y commit permite replicar el entrenamiento y verificar resultados.
- Evaluacion intermedia: sirve para comparar el rendimiento en el paso 2.000 con el modelo base y con el checkpoint final, midiendo el efecto del ajuste fino.
- Experimentos de agentes en entornos simulados: si el nombre "webshop" refleja el dominio, podria emplearse en tareas de compra simulada, aunque sin validacion publicada.
- Base para nuevos fine-tunes: al ser un modelo de 3B parametros, es manejable en hardware consumer para experimentacion academica.
- Docencia y formacion: util como ejemplo de artefacto de investigacion con trazabilidad completa de configuracion y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,6-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 para inferencia en fp16.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en fp16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI (compatibles con la arquitectura Llama; no verificadas para este checkpoint concreto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.2000.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128k tokens | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32k tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128k tokens | MIT | Hugging Face |

Los datos de parametros y contexto de los modelos comparativos son aproximados y pueden variar segun la version. El modelo objeto de esta ficha no dispone de benchmarks publicados que permitan una comparacion de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.248), no un modelo final entrenado hasta convergencia; su rendimiento puede ser inferior al de un modelo completamente ajustado.
- No se han publicado evaluaciones, benchmarks ni validacion externa; 0 descargas y 0 likes en el momento de la consulta.
- La model card no especifica idiomas soportados, contexto efectivo ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama-3.2-3B-Instruct, sin mitigaciones documentadas.
- Licencia llama3.2: implica restricciones de uso comercial segun los terminos de Meta; es necesario revisar la licencia completa antes de cualquier despliegue en produccion.
- El nombre del modelo sugiere un dominio especifico (WebShop) no confirmado; usarlo fuera de ese dominio sin evaluacion previa es arriesgado.
- No se publican pesos en formatos GGUF ni cuantizaciones listas para usar; habria que generarlas a partir de los safetensors.
- La fecha de creacion indicada (2026-12-10) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.2000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
