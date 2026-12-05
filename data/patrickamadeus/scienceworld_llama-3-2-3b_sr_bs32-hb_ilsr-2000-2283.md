# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283

## Resumen

El modelo `scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283`, publicado por el usuario patrickamadeus en Hugging Face, es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta. Se trata de un checkpoint intermedio de un entrenamiento, concretamente el paso 2.000 de una programación total de 2.283 pasos, del que solo se han publicado los pesos y no el estado del optimizador. El nombre del repositorio sugiere un entrenamiento orientado a tareas del entorno ScienceWorld (razonamiento científico y ejecución de experimentos), con un tamaño de batch de 32 y algún tipo de variante de entrenamiento identificada por las siglas SR e ILSR.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales según los pesos en safetensors, y se distribuye bajo la licencia Llama 3.2. Es relevante como artefacto de investigación para quienes estudian el ajuste fino de modelos pequeños en dominios científicos o de razonamiento agéntico, aunque su carácter de checkpoint intermedio y la ausencia de documentación detallada limitan su uso directo en producción.

La model card es extremadamente escueta: no incluye información sobre el dataset de entrenamiento, hiperparámetros, metodología ni resultados de evaluación. Esto convierte al modelo en un objeto de interés principalmente para reproducibilidad y experimentación, no como una alternativa lista para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y las innovaciones propias de la familia Llama 3.2, como el uso de RoPE para codificación posicional y una ventana de contexto nativa de 128.000 tokens en el modelo original. El fine-tune conserva esta estructura y solo modifica los pesos mediante entrenamiento adicional.

El entrenamiento se realizó durante 2.283 pasos con un tamaño de batch de 32, y el checkpoint publicado corresponde al paso 2.000. El nombre del repositorio incluye referencias a "scienceworld" y "ILSR", lo que apunta a un ajuste sobre el entorno ScienceWorld, un benchmark de razonamiento científico y ejecución de experimentos en texto. Sin embargo, no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se documenta ninguna innovación técnica adicional más allá del propio fine-tune.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento científico y ejecución de experimentos en el dominio de ScienceWorld, presumiblemente reforzado por el fine-tune.
- Soporte de tool calling y function calling, siempre que el modelo base lo conserve tras el ajuste (no confirmado en la documentación).
- Capacidades multilingües heredadas del modelo base (no verificadas para este checkpoint).
- No se documentan capacidades especiales adicionales como modo thinking, visión o audio.

## Casos de uso

- Investigación en razonamiento científico: el modelo puede emplearse para reproducir experimentos de ScienceWorld y evaluar cómo el fine-tune afecta al rendimiento en tareas de laboratorio simulado, gracias a su entrenamiento específico en ese entorno.
- Estudio de checkpoints intermedios: al ser el paso 2.000 de 2.283, permite analizar la evolución del aprendizaje y la estabilidad del entrenamiento en modelos pequeños.
- Prototipado de agentes de laboratorio: puede integrarse en pipelines que simulan experimentos científicos y requieren generación de acciones secuenciales, aunque su fiabilidad no está validada.
- Fine-tune posterior: sirve como punto de partida para ajustes adicionales en dominios científicos, dado su tamaño manejable de 3,6B parámetros.
- Evaluación comparativa de metodologías de ajuste: útil para comparar variantes de entrenamiento (SR, ILSR) sobre el mismo modelo base en tareas de razonamiento.
- Docencia y experimentación académica: su tamaño permite ejecutarlo en hardware de gama alta consumer para estudiar el efecto del fine-tune en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache, lo que sitúa el requisito práctico en torno a 10-12 GB.
- En cuantización de 8 bits: alrededor de 4 GB de pesos, con un requisito total de 6-8 GB.
- En cuantización de 4 bits: alrededor de 2 GB de pesos, con un requisito total de 4-6 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) para FP16 sin cuantizar; RTX 4070 Ti (12 GB) o RTX 3060 (12 GB) para cuantización 8 bits.
- Cabe en GPU consumer de gama media-alta con cuantización (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con bitsandbytes para cuantización.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283 | 3,6B | No disponible | Llama 3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Llama 3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

El modelo comparado es un fine-tune del primero de la lista, por lo que comparte arquitectura y licencia, pero carece de la documentación y validación del original. Frente a Qwen2.5-3B y Phi-3.5-mini, ofrece un enfoque específico en ScienceWorld pero sin datos públicos de rendimiento que permitan una comparación objetiva.

## Limitaciones y advertencias

- Checkpoint intermedio: al ser el paso 2.000 de 2.283, no representa el estado final del entrenamiento y puede tener un rendimiento inferior al modelo completamente entrenado.
- Ausencia de documentación: no se detallan datos de entrenamiento, hiperparámetros ni evaluación, lo que impide validar su calidad y reproducibilidad.
- Riesgo de alucinación: heredado del modelo base y potencialmente amplificado por el fine-tune en dominios especializados.
- Sesgos conocidos: no documentados, pero presumiblemente los del modelo base Llama 3.2, que incluyen sesgos de género, raza y sesgos culturales.
- Limitaciones de idioma: no se especifican los idiomas soportados; el fine-tune podría haber reducido capacidades multilingües del original.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial y requiere aceptar los términos de Meta, además de restricciones sobre usos prohibidos.
- Sin garantías para producción: la falta de benchmarks y de validación independiente desaconseja su uso en entornos productivos sin una evaluación exhaustiva previa.

## Enlaces

- [Hugging Face: patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283](https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [Licencia Llama 3.2](https://www.llama.com/llama3_2/license/)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
