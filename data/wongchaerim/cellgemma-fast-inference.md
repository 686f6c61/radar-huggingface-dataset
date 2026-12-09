# wongchaerim/cellgemma-fast-inference

## Resumen

CellGemma Fast Inference es una demostración de inferencia acelerada para el modelo `google/cellgemma-e4b`, orientada a la predicción de perturbaciones CRISPRi (interferencia CRISPR) en líneas celulares. El repositorio, publicado por el usuario wongchaerim, no contiene un modelo nuevo entrenado desde cero, sino un artefacto de despliegue (una aplicación Gradio) que implementa una técnica de inferencia denominada "shared-prefix zero-generation", con la que el autor afirma obtener entre 20 y 25 veces más velocidad que la generación autorregresiva convencional en hardware T4.

El interés del artefacto reside en el enfoque de optimización: en lugar de generar token a token de forma autorregresiva, se reutiliza un prefijo compartido para obtener directamente la salida en un único paso, lo que reduce drásticamente el coste computacional en una tarea de predicción biológica. El autor reporta un coeficiente de correlación de Pearson de +0,2842 sobre perturbaciones independientes en la línea celular K562 y un conjunto calibrado de 6.083 genes.

La información publicada es muy limitada: no se especifican arquitectura, número de parámetros, licencia, idiomas ni formato de pesos, y el repositorio no registra descargas ni interacciones. Se trata, por tanto, de un artefacto de investigación en fase temprana, con uso restringido a investigación y no apto para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es `google/cellgemma-e4b`, del que no se detalla la arquitectura en la información proporcionada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio es una aplicación Gradio con `app.py`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `google/cellgemma-e4b` ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). El nombre "e4b" sugiere, por convención de nomenclatura de la familia Gemma, una variante de aproximadamente 4.000 millones de parámetros, pero este dato no se confirma en la información proporcionada y no debe tomarse como verificado.

La innovación técnica documentada es el método de inferencia "shared-prefix zero-generation": se comparte un prefijo entre las consultas y se evita la decodificación autorregresiva completa, logrando según el autor una aceleración de 20 a 25 veces sobre generación autorregresiva en benchmarks con GPU T4. No se detalla el mecanismo interno de esta optimización, ni si implica caché de atención reutilizada, decodificación especulativa u otra técnica.

## Capacidades

- Predicción de perturbaciones CRISPRi: estimación del efecto de perturbaciones génicas en líneas celulares.
- Inferencia acelerada: generación en un solo paso mediante prefijo compartido, con aceleración reportada de 20 a 25 veces frente a generación autorregresiva.
- Calibración sobre 6.083 genes.
- Evaluación sobre perturbaciones independientes en la línea celular K562.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Cribado de perturbaciones CRISPRi a gran escala: el método permite evaluar miles de perturbaciones génicas en un tiempo reducido, lo que resulta adecuado para experimentos de cribado donde la latencia es un cuello de botella.
- Priorización de experimentos de laboratorio: dado el coste de los experimentos húmedos, la predicción previa permite seleccionar las perturbaciones con mayor probabilidad de efecto antes de ejecutarlas.
- Análisis exploratorio en líneas celulares: la calibración sobre K562 permite estudiar respuestas a perturbaciones en un contexto celular concreto y comparar con datos experimentales.
- Docencia y demostración: la interfaz Gradio de un clic facilita mostrar el flujo de predicción de perturbaciones en entornos académicos sin infraestructura compleja.
- Prototipado de pipelines bioinformáticos: el artefacto sirve como componente de inferencia rápida dentro de flujos de análisis que integren predicciones de expresión génica.
- Investigación metodológica sobre inferencia eficiente: el enfoque de prefijo compartido puede estudiarse y trasladarse a otras tareas de predicción biológica con modelos de lenguaje.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Aceleración frente a generación autorregresiva (T4) | 20–25× |
| Pearson en perturbaciones independientes K562 | +0,2842 |
| Genes calibrados | 6.083 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- GPU necesaria para inferencia práctica: el autor indica que se requiere GPU; el hardware sugerido en la configuración del espacio es `t4-small`.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible más allá de la T4 indicada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: aplicación Gradio (`app.py`) alojada como Space; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta la aceleración relativa de 20 a 25 veces; no se dan valores absolutos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de predicción de perturbaciones CRISPRi ni datos suficientes del modelo base para establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor declara explícitamente que no es apto para uso clínico.
- Rendimiento modesto: un Pearson de +0,2842 en K562 indica correlación débil; las predicciones no deben interpretarse como resultados experimentales.
- Sesgo de línea celular: la calibración se limita a K562 y 6.083 genes; la generalización a otras líneas celulares o genes no está documentada.
- Licencia no especificada: la ausencia de licencia impide determinar las condiciones de uso comercial o redistribución.
- Información técnica incompleta: sin arquitectura, parámetros, contexto ni formato de pesos, la reproducibilidad y la evaluación independiente quedan muy limitadas.
- Riesgo de alucinación: al tratarse de un modelo de lenguaje aplicado a biología, pueden generarse predicciones plausibles pero incorrectas sin señal de incertidumbre documentada.
- Madurez temprana: el repositorio no registra descargas ni interacciones y fue actualizado por última vez en diciembre de 2026, sin historial de mantenimiento.
- Dependencia del modelo base: el comportamiento y las restricciones de `google/cellgemma-e4b` condicionan el artefacto, y sus términos no se detallan aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wongchaerim/cellgemma-fast-inference
- Modelo base referenciado: https://huggingface.co/google/cellgemma-e4b
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos distintos de los anteriores.
