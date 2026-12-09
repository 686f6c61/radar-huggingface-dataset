# textclf/Llama-3.3-70B-Instruct-TQ-4bit

## Resumen

Llama-3.3-70B-Instruct-TQ-4bit es una cuantización a 4 bits del modelo denso meta-llama/Llama-3.3-70B-Instruct de Meta, publicada por el usuario textclf y generada con el esquema CQ (calibration-free quantization) de ThousandML. El objetivo es reducir el coste de memoria y de cómputo para servir un modelo de 70 000 millones de parámetros en infraestructura más modesta, manteniendo las capas lineales en 4 bits y dejando embeddings, normalizaciones y capa de salida en 16 bits.

La model card indica que el proceso CQ no requiere datos de calibración y que tras cuantizar cada matriz se comprueba su error (NMSE); cualquier matriz que supere el umbral de -22 dB se conserva automáticamente en 16 bits. El despliegue previsto es vLLM con el plugin `--quantization cq` (imagen Docker de ThousandML) y el ajuste fino mediante adaptadores GCMP sobre la base congelada en 4 bits.

Un detalle importante: el recuento de parámetros que muestra el Hub para este repositorio (4 233 371 648) no corresponde al tamaño real del modelo, sino al número de elementos de los tensores empaquetados en 4 bits; el modelo subyacente sigue siendo el Llama 3.3 70B Instruct original. El repo ocupa 42,2 GB y la licencia aplicable es la Llama 3.3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), basado en Llama 3.3 70B Instruct |
| Parametros totales | 70B en el modelo base; el Hub reporta 4 233 371 648 elementos en tensores empaquetados 4-bit (no equivalen al tamaño real) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.3 70B Instruct) |
| Tipos de cuantizacion | CQ 4-bit en capas lineales; embeddings, normas y capa de salida en 16 bits; matrices con error superior a -22 dB (NMSE) se mantienen en 16 bits |
| Idiomas soportados | en, fr, it, pt, hi, es, th, de |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors (libreria transformers; requiere plugin CQ para vLLM) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.3 70B Instruct, un transformer decoder-only denso de Meta con 70 000 millones de parámetros, ajustado por instrucciones. Esta ficha no aporta detalles adicionales sobre la composición del dataset de preentrenamiento ni sobre las fases de alineación (RLHF/DPO) del modelo original; esa información corresponde a la model card de Meta, no incluida aquí.

La innovación de esta publicación es el esquema de cuantización CQ de ThousandML: cuantiza a 4 bits las capas lineales sin necesidad de datos de calibración, verifica el error de cada matriz tras la cuantización y conserva en 16 bits aquellas cuyo error normalizado supera el umbral de -22 dB (NMSE). Además, la model card describe GCMP, un método de ajuste fino tipo adaptador (alternativa a LoRA) que entrena muchos menos parámetros que LoRA, mantiene la base congelada en CQ 4-bit y permite servir múltiples adaptadores desde un único servidor vLLM seleccionándolos por nombre en cada petición.

## Capacidades

- Generación de texto y conversación multi-turno en modo instrucción, heredadas de Llama 3.3 70B Instruct.
- Razonamiento, código y matemáticas: capacidades del modelo base; esta ficha no aporta evaluaciones específicas de la versión cuantizada.
- Multilingüismo declarado para en, fr, it, pt, hi, es, th y de.
- Ajuste fino mediante adaptadores GCMP sobre la base cuantizada, con datos en JSONL (texto plano o mensajes de chat).
- Servicio multi-adaptador: un solo servidor vLLM puede atender varios adaptadores GCMP, seleccionados por nombre en cada petición.
- API compatible con OpenAI (`/v1/chat/completions`) a través de vLLM.
- Soporte de tool calling y de agentes: no confirmado en la información proporcionada para esta versión cuantizada.

## Casos de uso

- Despliegue de un asistente conversacional de 70B en hardware limitado: la cuantización CQ 4-bit reduce la huella de memoria de las capas lineales frente a los pesos en 16 bits, lo que permite servir el modelo con menos GPUs que la versión original, manteniendo la API compatible con OpenAI.
- Atención al cliente automatizada: el modelo base soporta conversaciones multi-turno; con el contexto heredado de Llama 3.3 70B Instruct puede gestionar hilos largos, aunque conviene verificar el límite efectivo de contexto en esta cuantización.
- Personalización por cliente con adaptadores GCMP: entrenar un adaptador por dominio o cliente sobre la misma base congelada y servirlos todos desde un único vLLM, seleccionando el adaptador por petición, lo que simplifica el aislamiento de personalizaciones.
- Generación de código en pipelines internos: al ser una versión del 70B Instruct, es adecuado para tareas de completado y explicación de código; la integración se haría vía API OpenAI-compatible desde herramientas de CI/CD.
- Procesamiento multilingüe: resúmenes, traducción y atención en los ocho idiomas declarados (en, fr, it, pt, hi, es, th, de), útil para equipos con documentación en varios idiomas.
- Experimentación e investigación en cuantización: el esquema CQ con verificación por matriz (umbral -22 dB NMSE) permite estudiar el impacto de la cuantización 4-bit frente al modelo original con un coste de infraestructura menor.
- Fine-tuning de bajo coste: con Training Factory y adaptadores GCMP se pueden iterar adaptadores sobre la base 4-bit sin desplegar una copia completa en 16 bits para el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 42,2 GB, por lo que los pesos cuantizados requieren aproximadamente esa cifra de memoria más el overhead de KV cache y activaciones; no se especifica el desglose exacto en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, se necesita al menos una GPU con 48 GB o varias GPUs agregadas.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar los pesos completos en una sola unidad; sería necesario repartir entre varias GPUs o usar un modelo menor.
- Opciones de despliegue: vLLM con `--quantization cq` (imagen Docker `docker.io/thousandml/cq:4bit-main` o Training Factory instalado); en WSL2 se indica añadir `-e VLLM_WSL2_ENABLE_PIN_MEMORY=1`. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: los kernels nativos requieren una comprobación de licencia de ThousandML, gratuita durante el acceso anticipado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textclf/Llama-3.3-70B-Instruct-TQ-4bit | 70B (base); repo 42,2 GB | no disponible | CQ 4-bit (lineales), 16-bit (embeddings, normas, salida) | Llama 3.3 Community License | Hugging Face, requiere plugin CQ de ThousandML |
| meta-llama/Llama-3.3-70B-Instruct | 70B | no disponible en esta ficha | 16-bit (original) | Llama 3.3 Community License | Hugging Face, ecosistema estándar (vLLM, TGI, etc.) |
| Otras cuantizaciones 4-bit de Llama 3.3 70B (p. ej. GGUF/AWQ/GPTQ) | 70B | no disponible | 4-bit con calibración | Llama 3.3 Community License | Hugging Face, soporte amplio en llama.cpp/vLLM |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- La cuantización 4-bit introduce pérdida de precisión frente al modelo original; la model card mitiga el riesgo manteniendo en 16 bits las matrices con error superior a -22 dB NMSE, pero no se publican evaluaciones de calidad.
- El recuento de parámetros del Hub (4 233 371 648) es engañoso: refleja tensores empaquetados, no el tamaño real del modelo. No debe usarse para estimar requisitos de memoria.
- El despliegue requiere el plugin CQ de ThousandML y una comprobación de licencia para los kernels nativos; no es un formato estándar de vLLM ni de llama.cpp.
- Riesgo de alucinación inherente al modelo base Llama 3.3 70B Instruct; no se documentan evaluaciones específicas de esta versión.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base de Meta.
- Uso comercial sujeto a la Llama 3.3 Community License y a la política de uso aceptable de Meta; Training Factory y los componentes CQ/GCMP tienen su propia licencia.
- El contexto máximo efectivo no se especifica en esta ficha; conviene verificar el comportamiento del plugin CQ con secuencias largas antes de producción.
- El autor del repo (textclf) no coincide con el propietario de la herramienta de cuantización (thousandml) citada en la model card; conviene validar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/textclf/Llama-3.3-70B-Instruct-TQ-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Issues de soporte: https://github.com/thousandml/training-factory/issues
- Contacto: contact@thousandml.com
