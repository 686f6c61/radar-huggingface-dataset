# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1000.5248` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint intermedio de un proceso de entrenamiento mas largo: concretamente, los pesos correspondientes al paso 1.000 de un calendario de 5.248 pasos. El nombre codifica detalles del experimento (arm IWM, batch size 4, ventana de memoria WM.4728.4728, intervalo de logging IL.1000.5248) que apuntan a un trabajo de investigación sobre aprendizaje por experiencia imaginada en entornos tipo WebShop.

El modelo hereda la arquitectura y las capacidades del Llama 3.2 3B Instruct original, pero sus pesos han sido modificados mediante un entrenamiento adicional cuyo propósito exacto no se documenta en la model card. La información disponible es muy escasa: el autor solo indica que los pesos corresponden al paso 1.000 y que la configuración de entrenamiento, los hashes del dataset y el commit de git se guardan en la carpeta `resume/` del repositorio.

Por su naturaleza de checkpoint intermedio de investigación, con cero descargas y cero likes en el momento de la consulta, no es un modelo pensado para uso en producción, sino una instantánea reproducible de un experimento académico. Su relevancia es, por tanto, limitada al contexto de la investigación en agentes y aprendizaje por refuerzo o imitación sobre entornos de compra simulada (WebShop).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma que se mantenga tras el fine-tune) |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.000 de 5.248 |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606.752.256 parametros, atención con RoPE, normalización RMSNorm y activación SwiGLU, tal como se distribuye en el modelo base de Meta. No se introduce ningún cambio arquitectónico documentado en la información disponible.

El entrenamiento adicional se realizó sobre el modelo Instruct ya ajustado, partiendo de un proceso de 5.248 pasos del que este repositorio contiene únicamente el paso 1.000. El nombre del experimento (`srrwsabnomem`, arm `IWM`, branch `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) sugiere un trabajo de investigación sobre "experiencia imaginada" (imagined experience) aplicada a entornos WebShop, probablemente mediante aprendizaje por imitación o refuerzo con memoria de trabajo (WM) y sin memoria explícita (`nomem`). El batch size aparente es 4. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en esta fase. La carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, pero esa información no se ha incluido en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (si el fine-tune no ha degradado esta habilidad, lo cual no se documenta).
- Soporte de tool calling y function calling: no confirmado tras el fine-tune; el modelo base lo soporta, pero no hay evidencia de que se conserve.
- Razonamiento multi-paso y comportamiento de agente: el nombre del experimento (WebShop) sugiere que el fine-tune está orientado a tareas de agente en entornos de compra simulada, pero no se detalla qué capacidades concretas se han reforzado.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Visión o audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Reproducción de experimentos de investigación: el repositorio incluye la configuración y los hashes en `resume/`, lo que permite reproducir el entrenamiento hasta el paso 1.000 en un entorno controlado. Es el uso principal y más realista de este checkpoint.
- Estudio de la evolución del entrenamiento: al ser un checkpoint intermedio, permite comparar el comportamiento en el paso 1.000 con checkpoints posteriores del mismo run para analizar cómo evoluciona la política del agente.
- Evaluación de agentes en WebShop: el modelo puede desplegarse en el entorno WebShop para medir la tasa de éxito en tareas de compra simulada, aunque no se aportan métricas de referencia.
- Análisis de degradación de capacidades: útil para estudiar si el fine-tune sobre tareas de agente degrada las habilidades conversacionales o de instrucciones del modelo base.
- Punto de partida para fine-tunes posteriores: un investigador podría reanudar el entrenamiento desde este checkpoint si dispone del estado del optimizador (que no está en el repositorio) o usarlo como inicialización para otras tareas de agente.
- Docencia y experimentación con Llama 3.2 3B: al caber en GPUs de consumo, sirve para prácticas de ajuste fino y evaluación de modelos pequeños en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según la longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits (GGUF Q4_K_M), alrededor de 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 6 GB o más en cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. No se ha verificado la compatibilidad con cada uno de ellos para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este modelo) | 3.606.752.256 | No disponible | llama3.2 | Hugging Face, checkpoint intermedio | Fine-tune de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.752.896 (aproximado, según variante) | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial | Modelo base, con benchmarks publicados por Meta |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.000.000 (aproximado) | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial | Alternativa más ligera para hardware limitado |
| Qwen2.5-3B-Instruct | 3.090.000.000 (aproximado) | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

Los datos de parámetros de los modelos comparativos son aproximados y pueden variar según la variante exacta; no se dispone de resultados de benchmarks de este checkpoint para comparar rendimiento.

## Limitaciones y advertencias

- Checkpoint intermedio: solo contiene los pesos del paso 1.000 de 5.248, por lo que no representa el resultado final del entrenamiento y su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Sin estado del optimizador: el repositorio no incluye el estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta desde este punto sin disponer de la máquina original.
- Sin benchmarks ni evaluación: no hay métricas publicadas que permitan estimar su calidad en ninguna tarea.
- Riesgo de degradación: el fine-tune sobre tareas de agente puede haber erosionado capacidades del modelo base (instrucciones, conversación, tool calling), algo que no se ha documentado.
- Riesgo de alucinación: heredado del modelo base y potencialmente agravado por el ajuste fino sobre un dominio específico; no hay evaluación al respecto.
- Idiomas: no se especifican; se desconoce si el fine-tune ha reducido el soporte multilingüe del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos de la licencia de Meta antes de cualquier uso en producción.
- Sin soporte ni mantenimiento: el autor no ofrece garantías, y el modelo tiene cero descargas, lo que indica que no ha sido validado por la comunidad.
- Uso en producción desaconsejado: por su carácter de investigación y la ausencia de evaluación, no debería desplegarse en aplicaciones reales sin una validación exhaustiva previa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1000.5248)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [Repositorio de investigación: github.com/patrickamadeus/imagined-experience](https://github.com/patrickamadeus/imagined-experience)
- [Licencia Llama 3.2](https://www.llama.com/llama3_2/license/)
