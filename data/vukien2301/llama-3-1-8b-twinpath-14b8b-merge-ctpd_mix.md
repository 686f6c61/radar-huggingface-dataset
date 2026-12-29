# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_mix

## Resumen

`Llama-3.1-8B-twinpath-14b8b-merge-ctpd_mix` es un checkpoint experimental de destilación de conocimiento entre tokenizadores distintos (cross-tokenizer knowledge distillation) sobre Llama-3.1-8B. Lo publica el usuario `vukien2301` en Hugging Face y corresponde al checkpoint `ctpd_mix` de una ejecución TwinPath en la que un profesor `Qwen2.5-14B-Instruct` (revisión `cf98f3b3bbb4`) transfiere conocimiento a un estudiante `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (revisión `0deaf1b0b334`).

El modelo tiene 8.030.261.248 parámetros almacenados en bfloat16 y un repositorio de 16,1 GB. Su interés es metodológico más que de producto: es una variante de control que sustituye la ruta de pares de TwinPath por una combinación de CTPD (destilación cross-tokenizer) y verosimilitud de las respuestas elegidas, sumada a la ruta de tokens con dos pesos fijos (`tp_main` × 0,125 y `tp_kd` × 0,125, además de `ctpd_nll` × 1). Los prompts de preferencia provienen de `HuggingFaceH4/ultrafeedback_binarized` y los pesos se seleccionaron sobre preguntas de desarrollo.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados en los metadatos, y cuya licencia efectiva queda supeditada a la del checkpoint base y a la de Meta Llama. No es un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivado de Llama-3.1-8B), no disponible el detalle de capas y cabezas |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el autor publica pesos completos en bfloat16); al derivar de Llama-3.1-8B son tecnicamente posibles las cuantizaciones habituales del ecosistema, no verificadas para este checkpoint |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en los metadatos; la model card remite a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y a la Licencia de la comunidad de Llama 3.1 de Meta |
| Formato de pesos | Safetensors en bfloat16, con tokenizer incluido; compatible con la libreria `transformers` |

## Arquitectura y entrenamiento

La base es un Llama-3.1-8B de 8,03 mil millones de parámetros en bfloat16. Sobre el checkpoint `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` se aplican, según el autor, tres contribuciones ponderadas: `ctpd_nll` con peso 1, `tp_main` con peso 0,125 y `tp_kd` con peso 0,125. El propio autor describe este checkpoint como un control en el que la ruta de pares de TwinPath se reemplaza por CTPD ajustado más la verosimilitud de las respuestas elegidas, sumado a la ruta de tokens con los mismos dos pesos.

El proceso es destilación de conocimiento cross-tokenizer: el profesor es `Qwen2.5-14B-Instruct` (revisión `cf98f3b3bbb4`) y el estudiante un Llama-3.1-8B, de modo que las distribuciones del profesor y las del estudiante operan sobre vocabularios distintos. Los datos de preferencia utilizados para los prompts proceden de `HuggingFaceH4/ultrafeedback_binarized`. La ejecución se identifica como `14b8b-merge` con semilla de entrenamiento 0, y los pesos de las componentes se eligieron sobre preguntas de desarrollo. No se informa del número de tokens de entrenamiento, de la composición completa del dataset, ni de si hubo etapas adicionales de RLHF, DPO o decodificación especulativa. El repositorio incluye un archivo `training.json` con la receta exacta de la fusión de pesos.

## Capacidades

- Generación de texto conversacional en bilingüe/multilingüe no verificado: los metadatos no declaran idiomas y la base Tulu-3 hereda el soporte de Llama-3.1, pero no hay confirmación en la información disponible.
- Ajuste guiado por preferencias derivado del uso de `HuggingFaceH4/ultrafeedback_binarized`, orientado a respuestas conversacionales.
- Destilación de razonamiento y estilo a partir de un profesor de 14 B (Qwen2.5-14B-Instruct), lo que previsiblemente mejora la calidad de respuesta respecto al checkpoint SFT del estudiante, si bien no se aportan mediciones.
- Soporte de tool calling / function calling: no disponible como capacidad verificada; depende de lo que conserve el checkpoint SFT base y no se documenta en la model card.
- Modo de razonamiento con etiquetas think: no disponible; la model card no lo menciona.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es únicamente text-generation.
- Integración con bibliotecas del ecosistema: `transformers`, `text-generation-inference` y endpoints compatibles, según las etiquetas del Hub.

## Casos de uso

- Investigación en destilación cross-tokenizer: el caso de uso principal es reproducir o comparar la variante de control CTPD frente a la ruta de pares de TwinPath usando como referencia el checkpoint y el `training.json` publicado; permite aislar el efecto de cada componente de pérdida sin entrenar desde cero.
- Evaluación de la transferencia de un profesor de 14 B a un estudiante de 8 B: sirve para medir cuánta capacidad de Qwen2.5-14B-Instruct se conserva en un Llama-3.1-8B en tareas de desarrollo, útil en laboratorios que buscan modelos de 8 B desplegables en GPUs de consumo.
- Punto de partida para ajuste fino propio: al ser un checkpoint completo en bfloat16 con tokenizer incluido, puede cargarse con `AutoModelForCausalLM` y usarse como inicialización de un SFT o de un DPO posterior en un dominio concreto.
- Estudio comparado de técnicas de preferencia: los prompts de `HuggingFaceH4/ultrafeedback_binarized` permiten construir bancos de evaluación reproducibles para contrastar checkpoints derivados del mismo estudiante SFT.
- Generación de texto en prototipos internos: puede emplearse en entornos de pruebas para conversación y redacción asistida con 8 B de parámetros, siempre que se acepten los términos de la licencia heredada de Llama 3.1.
- Referencia negativa en ablas de control: al tratarse explícitamente de un control, resulta útil para quantificar si la ruta de pares aporta mejora real sobre CTPD+verosimilitud en tareas de razonamiento y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB de pesos (8,03 B × 2 bytes) más la sobrecarga de activaciones y caché KV; se recomiendan 20-24 GB reales.
- En cuantización de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, alrededor de 4,5-5 GB, más overhards de activaciones.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bfloat16 sin restricciones; RTX 4090 (24 GB) o RTX A6000 para bfloat16 en pila única con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 16 GB si se cuantiza a 8 o 4 bits; en tarjetas de 8 GB solo con cuantizaciones de 4 bits y contexto reducido.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (snippet incluido en la model card), Text Generation Inference (la etiqueta `text-generation-inference` figura en el Hub), vLLM, llama.cpp/Ollama tras conversión a GGUF y endpoints compatibles.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones y el checkpoint tiene 0 descargas registradas.
- Tamaño de almacenamiento: 16,1 GB de repositorio, coherente con pesos completos en bfloat16 y ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-twinpath-14b8b-merge-ctpd_mix | 8,03 B | No disponible | No disponible | Sujeta a la del SFT base y a la de Llama 3.1 | 0 descargas, 0 likes |
| xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (checkpoint base) | 8,03 B | No disponible en la informacion | No disponible | No disponible | Checkpoint del que deriva este modelo |
| Qwen/Qwen2.5-14B-Instruct (profesor) | 14 B | No disponible en la informacion | No disponible | No disponible en la informacion | Repositorio público referenciado (revisión `cf98f3b3bbb4`) |
| Llama-3.1-8B-Instruct | 8,03 B | No disponible en la informacion | No disponible | Licencia de la comunidad de Llama 3.1 | Modelo oficial de Meta |

La tabla se limita a los modelos citados en la información proporcionada; no hay resultados de benchmarks que permitan una comparación cuantitativa entre ellos.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: sin MMLU, HumanEval ni GSM8K, no es posible afirmar que la destilación haya mejorado al estudiante SFT; el autor lo presenta como control y los pesos se eligieron sobre preguntas de desarrollo, lo que induce riesgo de sobreajuste a ese conjunto.
- Licencia no declarada en el Hub: el uso comercial está condicionado por la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y por la Licencia de la comunidad de Llama 3.1 de Meta, que impone obligaciones de atribución y umbrales de usuarios mensuales. Debe verificarse antes de cualquier despliegue productivo.
- Idiomas no declarados: la model card no confirma la calidad en castellano ni en otras lenguas, aunque la base Llama 3.1 tenga soporte multilingüe.
- Contexto no especificado: la longitud de contexto efectiva de este checkpoint no está documentada; no debe asumirse que conserve los 128 K de Llama 3.1.
- Riesgo de alucinación: al ser un modelo derivado con ajuste por preferencias sobre datos conversacionales y sin indicaciones de calibración ni de verificación factual, presenta el riesgo habitual de generar contenido plausible pero incorrecto; no se documentan medidas mitigadoras.
- Sesgos: no se publica análisis de sesgos ni de toxicidad; hereda los del dataset UltraFeedback y los del modelo base.
- Reproducibilidad: los pesos exactos de la fusión dependen de un archivo auxiliar (`training.json`) que no se ha podido inspeccionar en esta ficha; sin él, replicar la receta no es completo.
- Naturaleza experimental: 0 descargas y 0 likes, publicación de un autor individual, sin revisión externa. No debe asumirse estabilidad de API ni soporte.
- Compatibilidad de tooling: la tokenización y el formato de prompt no están documentados; derivados de Llama 3.1 exigen plantillas concretas y CTPD cross-tokenizer puede haber introducido cambios de distribución en el vocabulario del estudiante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-ctpd_mix
- Checkpoint base del estudiante: https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Profesor Qwen 2.5 14B Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Modelo oficial Llama 3.1 8B Instruct (referencia de licencia y arquitectura): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
