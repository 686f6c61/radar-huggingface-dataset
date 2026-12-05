# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.3500.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.3500.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación más que de un modelo listo para producción: los pesos corresponden al paso 3.500 de un entrenamiento planificado de 5.297 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemo, brazo SRmemo, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del repositorio sugiere un entrenamiento orientado a tareas de tipo WebShop (compra interactiva en entorno web simulado) combinado con alguna variante de memoria o refuerzo (SRmemo), aunque la model card no lo explicita.

El modelo hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct: un transformer denso de 3.212.749.824 parámetros (dato real de los safetensors), con licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 12,9 GB, lo que incluye tanto los pesos en precisión completa como el directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de reproducción del experimento: no hay pipeline declarado, no se listan idiomas soportados, no hay descargas ni likes, y la model card se limita a documentar la procedencia del checkpoint. Es útil para quien quiera retomar o auditar el entrenamiento, no como modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda de Llama 3.2 3B Instruct) |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el base Llama 3.2 3B Instruct soporta 128k, pero no se confirma para este checkpoint) |
| Tipos de cuantización | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con 3.212.749.824 parámetros. El checkpoint publicado es el resultado de un ajuste fino sobre ese modelo base, del que no se detallan en la model card ni la composición del dataset ni el número de tokens utilizados. Lo que sí se documenta es el estado del entrenamiento: paso 3.500 de un schedule de 5.297 pasos, dentro de una ejecución con identificador NR_RUN=srrwsmemo y brazo SRmemo, en la rama repro/srreal del repositorio imagined-experience.

El repositorio incluye únicamente los pesos; el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir o continuar el run. No se especifica si hubo RLHF, DPO u otra fase de alineación adicional más allá de la del modelo base, ni se describen innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (propia del Instruct base).
- Posible especialización en tareas de interacción tipo WebShop (compra en entorno web simulado), sugerida por el nombre del checkpoint, aunque no confirmada en la model card.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el base Llama 3.2 3B Instruct lo soporta, pero el ajuste fino podría haberlo alterado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.
- Capacidad de agente y razonamiento multi-paso: no confirmada para este checkpoint.

## Casos de uso

- Reproducción de experimentos de investigación: el directorio `resume/` con configuración, hashes de dataset y commit permite reanudar o auditar el entrenamiento desde el paso 3.500, lo que resulta adecuado para estudios de reproducibilidad en ajuste fino.
- Estudio de técnicas de memoria o refuerzo (SRmemo): el nombre del brazo sugiere una variante de memoria; el checkpoint sirve para comparar su comportamiento frente al modelo base en tareas de decisión secuencial.
- Evaluación de agentes en entornos WebShop: si el ajuste está orientado a compra interactiva, puede emplearse para medir la degradación o mejora respecto al base en tareas de navegación y selección de productos.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, puede usarse como inicialización para fine-tunes adicionales que aprovechen el estado parcial del entrenamiento.
- Análisis de deriva respecto al base: comparar las salidas de este checkpoint con las de meta-llama/Llama-3.2-3B-Instruct permite cuantificar el efecto del ajuste en dominios concretos.
- Docencia y experimentación con Llama 3.2 3B: su tamaño (3.200 millones de parámetros) permite ejecutarlo en hardware de gama alta de consumo, lo que facilita prácticas de ajuste fino y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 6,4 GB solo para pesos (3.212.749.824 parámetros × 2 bytes); en cuantización de 8 bits, unos 3,2 GB; en 4 bits, unos 1,6 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 en contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al publicarse solo safetensors, requiere conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.3500.5297 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128k | MIT | Hugging Face |

La comparación con Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct se ofrece como referencia de categoría (modelos densos de ~3B parámetros para instrucciones); los datos de parámetros y contexto de esos modelos provienen de sus model cards públicas y no de la información proporcionada para este checkpoint. No hay datos de rendimiento comparativo para este modelo.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.297, por lo que no representa el estado final del entrenamiento y su calidad puede ser inferior a la del modelo convergido.
- Sin datos de evaluación: no hay benchmarks, métricas ni pipeline declarado, lo que impide validar su rendimiento.
- Idiomas no especificados: no se documenta qué idiomas mantiene tras el ajuste fino.
- Riesgo de alucinación: heredado del base Llama 3.2 3B Instruct y potencialmente alterado por el ajuste, sin evaluación disponible.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, cuyos hashes están en `resume/` pero no se describen en la model card.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue en producción.
- Uso en producción no recomendado sin evaluación previa: al ser un artefacto de investigación con 0 descargas y sin documentación de capacidades, no debería desplegarse sin validación exhaustiva.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento sin acceso a la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.3500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
