# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1500.5248

## Resumen

El modelo `webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1500.5248` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 1.500 de un schedule de 5.248 pasos, dentro de un experimento identificado internamente como `srrwsiwm`, con la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada) con alguna variante de "imagined experience" o "world model".

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct original: un transformer decoder-only de aproximadamente 3.606 millones de parámetros (3,6 mil millones), con licencia Llama 3.2 y pesos en formato safetensors. No se trata de un modelo de propósito general publicado oficialmente, sino de un artefacto de investigación con cero descargas y cero "likes" en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

Su relevancia es limitada fuera del contexto del experimento concreto para el que fue entrenado. No se dispone de información sobre el dataset de ajuste, los hiperparámetros, la composición de las instrucciones ni los resultados de evaluación. Cualquier uso en producción requeriría una evaluación independiente exhaustiva, dado que el autor solo publica los pesos y una referencia al repositorio de entrenamiento, sin documentación de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO. El fine-tune publicado por `patrickamadeus` parte de esos pesos y aplica un entrenamiento adicional cuyo objetivo exacto no se documenta en la model card.

La única información de entrenamiento disponible es que los pesos corresponden al paso 1.500 de un schedule de 5.248 pasos, con batch size 4 (según el sufijo `bs4`), en el brazo "IWM" de la ejecución `srrwsiwm`, rama `repro/srreal` del repositorio `imagined-experience`. El autor indica que el estado del optimizador se conserva en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El nombre del modelo (`webshop`, `IWM`, `WM`, `IL`) sugiere un experimento de aprendizaje por imitación o modelado de mundo sobre entornos WebShop, pero esto es una inferencia a partir de la nomenclatura y no un dato confirmado.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones (instruction following) gracias al ajuste SFT original de Meta.
- Soporte de tool calling / function calling heredado del modelo base, aunque no verificado tras el fine-tune.
- Razonamiento multi-paso y uso en agentes: plausible por el nombre del experimento (`webshop`, `IWM`), pero no documentado ni evaluado.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Modo "thinking" o etiquetas think: no documentado.
- Visión y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Investigación en entornos WebShop: el modelo podría emplearse como política de agente en tareas de compra simulada, dado el nombre del experimento, aunque no hay evidencia publicada de su rendimiento en dicha tarea.
- Reproducción de experimentos: sirve como checkpoint intermedio para reproducir el entrenamiento descrito en el repositorio `imagined-experience`, comparando el paso 1.500 con checkpoints posteriores.
- Fine-tuning posterior: al ser un modelo de 3,6 mil millones de parámetros con licencia Llama 3.2, puede servir como punto de partida para ajustes adicionales en tareas de agentes.
- Evaluación comparativa de checkpoints: útil para estudiar cómo evoluciona el rendimiento a lo largo del schedule de 5.248 pasos.
- Prototipado de agentes conversacionales con tool calling: el modelo base soporta function calling, por lo que podría integrarse en pipelines de agentes, aunque requeriría validación del fine-tune.
- Docencia y experimentación académica: adecuado para cursos o talleres sobre ajuste fino de LLMs y reproducción de experimentos, dado su tamaño manejable y su documentación mínima pero trazable (commit, hashes, configuración en `resume/`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos.
- VRAM estimada en cuantización de 4 bits (si se generara GGUF): alrededor de 2,5 GB para pesos.
- GPU recomendadas: NVIDIA A100 (40/80 GB) o H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 con comodidad.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con PyTorch. No se proporcionan cuantizaciones oficiales, por lo que habría que generarlas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1500.5248 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, ampliamente evaluado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva |

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: no hay benchmarks, ni métricas de calidad, ni validación por parte de la comunidad (0 descargas, 0 likes).
- Checkpoint intermedio: solo corresponde al paso 1.500 de 5.248, por lo que no es el resultado final del entrenamiento y su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Riesgo de alucinación: heredado del modelo base y potencialmente incrementado por el fine-tune, sin datos que lo cuantifiquen.
- Sesgos conocidos: los del Llama 3.2 3B Instruct original, no evaluados tras el ajuste.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe correcto.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial (política de uso aceptable de Meta, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para ciertos usos). Es necesario revisar los términos completos antes de un uso comercial.
- Falta de documentación sobre el dataset de entrenamiento: impide evaluar riesgos de contaminación o de sesgos específicos del fine-tune.
- No se proporcionan cuantizaciones oficiales: cualquier despliegue eficiente requiere conversión manual.
- El nombre del modelo sugiere un dominio muy específico (WebShop), por lo que su uso generalista puede degradar el rendimiento respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.1500.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
