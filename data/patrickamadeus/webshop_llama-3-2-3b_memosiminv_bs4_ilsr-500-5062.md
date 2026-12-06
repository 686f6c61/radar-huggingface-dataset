# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de los pesos correspondientes al paso 500 de un entrenamiento planificado de 5.062 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemoqinv, con la variante (arm) MemoSimInv y la rama de código repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. No es un modelo final pulido ni una release estable, sino una instantánea de investigación.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, con 3.212.749.824 parámetros reales según los safetensors publicados. El nombre sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada) con una estrategia denominada MemoSimInv, aunque la model card no detalla la composición del dataset ni el objetivo de entrenamiento.

Su relevancia es limitada fuera del contexto de investigación del autor: cuenta con cero descargas, un único "like" y no incluye información sobre benchmarks, idiomas o pipeline. Resulta útil únicamente como artefacto reproducible para quien quiera inspeccionar el estado intermedio de este experimento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (se asume la del modelo base, 128.000 tokens, sin confirmar por el autor) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint conserva la estructura del modelo base; el autor no documenta cambios arquitectónicos.

El entrenamiento corresponde al paso 500 de un schedule de 5.062 pasos, con tamaño de batch 4 (bs4) y una variante denominada MemoSimInv dentro de la ejecución srrwsmemoqinv. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se especifican el número total de tokens vistos, la composición del dataset, ni si hubo RLHF, DPO o supervisión adicional. Tampoco se publica el estado del optimizador, que permanece en la máquina de entrenamiento.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad potencial de seguir instrucciones y mantener diálogos multi-turno, sujeta a la degradación propia de un checkpoint intermedio (paso 500 de 5.062).
- Soporte de tool calling y function calling: no confirmado por el autor; el modelo base lo soporta, pero el ajuste fino podría haberlo alterado.
- Capacidades de agente y razonamiento multi-paso: el nombre del experimento (WebShop) sugiere entrenamiento orientado a entornos interactivos, pero no se documenta el resultado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles; el modelo base no incluye visión.

## Casos de uso

- Reproducción de experimentos de investigación: el repositorio incluye configuración, hashes y commit, lo que permite replicar el estado del entrenamiento en el paso 500 para estudiar la dinámica de aprendizaje.
- Análisis de checkpoints intermedios: útil para comparar la evolución de las capacidades del modelo a lo largo del schedule de 5.062 pasos.
- Evaluación de la estrategia MemoSimInv: sirve como artefacto para medir el efecto de esta variante concreta en tareas de tipo WebShop.
- Estudio de ajuste fino sobre Llama 3.2 3B: permite analizar cómo un fine-tuning con batch 4 y 500 pasos afecta al comportamiento del modelo base.
- Docencia y experimentación académica: adecuado para demostrar el impacto de checkpoints parciales en la calidad de generación.
- Base para continuar el entrenamiento: al conservar la configuración en `resume/`, puede reanudarse el schedule desde el paso 500 en la máquina original.

No se recomienda su uso en producción, atención al cliente ni generación de código en entornos reales, dado su carácter de checkpoint intermedio sin evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB (requiere convertir los safetensors a GGUF, no incluido en el repo).
- GPU recomendadas: A100, H100 o L40S para fp16 sin cuantizar; RTX 4090, RTX 4080 o RTX 3090 para fp16 con margen; RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en modelos con al menos 8 GB de VRAM en fp16 y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, y transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio, sin evaluación |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, evaluado y estable |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.800.000.000 aprox. | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio: representa el paso 500 de 5.062, por lo que su calidad y coherencia pueden ser inferiores a las de un modelo completamente entrenado.
- Ausencia total de evaluación: no hay benchmarks, métricas ni análisis cualitativo publicados.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 3.2, que no se detallan en la model card.
- Riesgo de alucinación: no evaluado; en checkpoints parciales suele ser elevado.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el fine-tuning preserva la ventana de 128.000 tokens del modelo base.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, atribución "Built with Llama" y restricciones de redistribución; debe revisarse antes de cualquier uso en producción.
- Caveat para producción: cero descargas y un único "like" indican que no ha sido validado por la comunidad; no debe desplegarse sin una evaluación propia exhaustiva.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento fuera de la máquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
