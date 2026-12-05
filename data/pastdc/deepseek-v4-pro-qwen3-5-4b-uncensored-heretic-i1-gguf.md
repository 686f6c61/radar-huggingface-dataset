# pastdc/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF es una cuantización en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario pastdc. Se trata de una destilación de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) que combina la arquitectura Qwen3.5 con técnicas de entrenamiento supervisado (SFT) y razonamiento destilado, presumiblemente a partir de trazas de modelos DeepSeek. El sufijo "heretic" y "uncensored" indica que el modelo ha sido sometido a un proceso de eliminación de alineamiento de seguridad (abliteration o decensoring), lo que elimina las negativas a responder sobre determinados temas.

El modelo se distribuye exclusivamente en formato GGUF con cuantizaciones i1 (imatrix), pensadas para inferencia eficiente en CPU y GPU de consumo mediante llama.cpp y derivados. El repositorio ocupa 39,2 GB, lo que refleja la presencia de múltiples niveles de cuantización en un mismo paquete. Soporta seis idiomas declarados (inglés, chino, coreano, japonés, español y ruso) y está etiquetado con capacidades de razonamiento, matemáticas y STEM.

Su relevancia es limitada pero específica: ofrece un modelo pequeño (4B) con ventana de contexto presumiblemente amplia (herencia de Qwen3.5), capacidad de razonamiento destilado y sin restricciones de contenido, lo que lo hace atractivo para experimentación en entornos controlados, investigación sobre alineamiento y despliegues locales donde el filtrado de seguridad sea un estorbo. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5), con destilación de razonamiento |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con cuantizaciones i1 (imatrix); niveles concretos no detallados |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 39,2 GB con multiples variantes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.5, con aproximadamente 4,3 mil millones de parámetros. El modelo base (xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic) se presenta como una destilación: las etiquetas incluyen "distillation", "reasoning", "sft" y "mtp" (multi-token prediction), lo que sugiere que el entrenamiento combinó supervisión fina sobre trazas de razonamiento generadas por un modelo mayor (presumiblemente de la familia DeepSeek) y posiblemente objetivos de predicción multi-token. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

El proceso "heretic" corresponde a una técnica de eliminación de alineamiento (abliteration) que modifica los pesos para suprimir la dirección de rechazo aprendida durante el ajuste de seguridad. Esta edición se aplicó antes de la cuantización; el publicador pastdc únicamente ha generado las variantes GGUF con imatrix (i1), sin aportar información adicional sobre el proceso de cuantización ni sobre calibración. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en seis idiomas (en, zh, ko, ja, es, ru).
- Razonamiento explícito destilado, con soporte de etiquetas think para cadenas de pensamiento.
- Resolución de problemas matemáticos y de ámbito STEM, según las etiquetas del repositorio.
- Generación y explicación de código, aunque sin confirmación de benchmarks específicos.
- Respuestas sin filtrado de seguridad en temas sensibles (contenido "uncensored").
- Compatibilidad con endpoints (tag "endpoints_compatible") y uso con text-generation-inference.
- No se declara soporte explícito de tool calling ni de visión o audio.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteración comparando sus respuestas con las del modelo base alineado, en un entorno de laboratorio controlado.
- Despliegue local en hardware de consumo: al ser un GGUF de 4B con cuantización i1, cabe en GPU de gama media y en CPU, lo que facilita prototipos sin infraestructura cloud.
- Generación de código asistida en local: integrable en editores mediante llama.cpp u Ollama para autocompletado y explicación de fragmentos, sin dependencia de API externa.
- Razonamiento matemático y STEM en entornos educativos: útil para generar explicaciones paso a paso con etiquetas think en problemas de física o cálculo, siempre con revisión humana.
- Traducción y conversación multilingüe: cubre seis idiomas declarados, adecuado para asistentes internos en equipos con personal de esas lenguas.
- Experimentación con destilación y MTP: sirve como caso de estudio para quienes investigan técnicas de multi-token prediction en modelos pequeños.
- Generación de contenido creativo sin restricciones: para proyectos editoriales o de ficción que requieran respuestas no filtradas, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 3 y 5 GB para cuantizaciones de 4 bits (Q4_K_M o i1-Q4), y entre 8 y 10 GB para cuantizaciones de 8 bits.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; en datacenter, A100 o H100 para servir múltiples instancias.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 6 GB o más usando cuantización de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (según etiquetas) y servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles; dependerán del nivel de cuantización y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF, acceso restringido |
| Qwen2.5-3B-Instruct | ~3B | 32K | Apache 2.0 | safetensors y GGUF, abierto |
| Llama-3.2-3B-Instruct | ~3B | 128K | Llama 3.2 Community | safetensors y GGUF, abierto |
| Phi-3.5-mini-instruct | ~3,8B | 128K | MIT | safetensors y GGUF, abierto |

La comparación de rendimiento no está disponible al no haberse publicado benchmarks. Frente a las alternativas, la principal diferencia es la ausencia de filtrado de seguridad y la destilación de razonamiento, a costa de un acceso restringido y una documentación muy escasa.

## Limitaciones y advertencias

- La eliminación de alineamiento puede producir contenido ofensivo, peligroso o ilegal; no apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación al ser un modelo pequeño destilado y sin benchmarks publicados.
- No se documenta la longitud de contexto real; no asumir ventanas largas sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales (por ejemplo, en la UE) si no se filtra.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad automática.
- Documentación mínima: sin model card detallada, sin datos de entrenamiento ni de evaluación; uso en producción desaconsejado sin validación propia.
- El repositorio es de gran tamaño (39,2 GB) por incluir múltiples cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
