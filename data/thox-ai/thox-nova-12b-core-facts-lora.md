# Thox-ai/thox-nova-12b-core-facts-lora

## Resumen

thox-nova-12b-core-facts-lora es un adaptador LoRA (PEFT) desarrollado por Thox-ai sobre el modelo base google/gemma-4-12b-it. Se trata de un ajuste fino supervisado (SFT) orientado a inyectar un conjunto de hechos internos de la compañía ("THOX-facts", también denominado Nova Core) en un modelo de 12.000 millones de parámetros con capacidades conversacionales.

El adaptador emplea un rango LoRA de 16 y un alpha de 32, lo que lo convierte en un artefacto ligero (el repositorio ocupa 1,7 GB) pensado para cargarse sobre el modelo base mediante la librería PEFT. El propio autor lo marca explícitamente como "not-for-release" e "internal only": según la model card, no supera la puerta de calidad de hechos de la empresa y no debe publicarse ni promocionarse.

Su relevancia es limitada fuera del contexto interno de Thox-ai. Aun así, resulta un ejemplo ilustrativo de cómo se documenta un adaptador LoRA de ajuste factual sobre un modelo Gemma de última generación, incluyendo el aviso de visibilidad que aclara que el repositorio es público en el Hub aunque la tarjeta original lo describiera como privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base google/gemma-4-12b-it) |
| Parametros totales | No disponible (modelo base de 12B; el adaptador LoRA r=16 ocupa 1,7 GB en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma (Gemma License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA con rango r=16 y alpha=32, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base google/gemma-4-12b-it. La arquitectura subyacente es la del modelo base, un transformer decoder-only de 12.000 millones de parámetros; el adaptador añade matrices de bajo rango en las capas seleccionadas sin modificar los pesos originales.

El entrenamiento se centró en un conjunto de datos denominado "THOX-facts (Nova Core)", orientado a que el modelo memorice y reproduzca hechos internos de la compañía. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el adaptador falla la puerta de calidad de hechos de la empresa ("fails the THOX company-facts gate"), lo que sugiere que el ajuste no alcanzó el rendimiento esperado en su objetivo declarado.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 12B.
- Ajuste específico para reproducir hechos internos de Thox-ai (conjunto "THOX-facts / Nova Core"), aunque el autor indica que no supera la evaluación de calidad.
- Capacidades del modelo base (razonamiento, código, matemáticas) potencialmente preservadas, aunque no verificadas en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Prototipado interno de asistentes factuales de empresa: el adaptador puede cargarse sobre Gemma 4 12B para experimentar con la inyección de hechos corporativos mediante LoRA sin reentrenar el modelo completo, útil para validar pipelines de SFT factual antes de escalar.
- Investigación sobre ajuste fino eficiente: sirve como referencia reproducible de un LoRA r=16 sobre un modelo de 12B, útil para estudiar el efecto de adaptadores de bajo rango en la retención de conocimiento factual.
- Evaluación de puertas de calidad ("gates") en MLOps: al estar documentado como fallo de una puerta de calidad, es un caso de estudio sobre cómo integrar evaluaciones automáticas de factualidad en el ciclo de vida de un adaptador.
- Base para experimentos de merging de adaptadores: el adaptador puede combinarse con otros LoRA sobre el mismo modelo base para analizar interferencias entre conjuntos de conocimiento.
- Docencia y formación en PEFT: ejemplo mínimo de carga con `PeftModel.from_pretrained` sobre un modelo Gemma, útil en talleres sobre adaptadores LoRA.
- Análisis de licencias y publicación de artefactos: el caso ilustra las implicaciones de publicar adaptadores derivados de modelos con licencia Gemma y las notas de visibilidad del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el adaptador no supera la puerta de calidad de hechos de la compañía ("fails the THOX company-facts gate"), sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargarse sobre el modelo base Gemma 4 12B, los requisitos son los del modelo base (aproximadamente 24 GB en fp16 para 12B, estimación estándar no confirmada en la información proporcionada).
- GPU recomendadas: no disponible en la información proporcionada; para un modelo de 12B en precisión completa se suelen emplear A100, H100 o RTX 4090 con cuantización.
- Cabe en GPU de consumo: no confirmado; dependerá de la cuantización aplicada al modelo base.
- Opciones de despliegue: carga mediante PEFT + Transformers (ejemplo incluido en la model card con `AutoModelForCausalLM` y `PeftModel.from_pretrained`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| thox-nova-12b-core-facts-lora | LoRA sobre Gemma 4 12B-it | 12B (base) + adaptador r=16 | No disponible | gemma | not-for-release (interno) |
| google/gemma-4-12b-it | Modelo base instruction-tuned | 12B | No disponible | gemma | Público |
| Adaptadores LoRA genéricos sobre Gemma 4 12B | LoRA | 12B (base) | No disponible | gemma | Variable |

No se dispone de información sobre otros adaptadores LoRA comparables específicos en la documentación proporcionada; la comparativa se limita al modelo base y a la categoría general de adaptadores PEFT.

## Limitaciones y advertencias

- El autor lo marca explícitamente como "not-for-release" e "internal only": no debe publicarse ni promocionarse, y falla la puerta de calidad de hechos de la compañía.
- Riesgo de alucinación factual: al ser un adaptador de ajuste factual que no supera la evaluación, puede reproducir hechos internos de forma incorrecta o incompleta.
- Idioma limitado al inglés (`language: en`); no se garantiza rendimiento en castellano u otros idiomas.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los términos de la Gemma License, que imponen restricciones y obligaciones específicas.
- El repositorio es público en el Hub pese a que la tarjeta original lo describía como privado; los límites de uso y la licencia siguen aplicando.
- No hay datos de benchmarks, contexto máximo ni cuantizaciones soportadas, lo que dificulta evaluar su idoneidad en producción.
- El adaptador depende del modelo base google/gemma-4-12b-it; cualquier cambio o retirada del base afecta a su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-core-facts-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentación de Thox: https://docs.thox.ai
