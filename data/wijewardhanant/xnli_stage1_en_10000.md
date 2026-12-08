# WijewardhanaNT/xnli_stage1_en_10000

## Resumen

WijewardhanaNT/xnli_stage1_en_10000 es un adaptador LoRA (PEFT) publicado en Hugging Face por el usuario WijewardhanaNT, construido sobre el modelo base meta-llama/Llama-2-7b-hf. Por el identificador y la nomenclatura del repositorio, se trata de la primera etapa de un ajuste fino orientado a la tarea XNLI (inferencia de lenguaje natural multilingue) sobre un subconjunto de 10.000 ejemplos en ingles. El repositorio no incluye model card sustantiva: todas las secciones del README son plantillas sin rellenar.

El modelo no es un modelo fundacional autonomo, sino un delta de pesos LoRA que debe combinarse con Llama-2-7B para su uso. Esto implica que hereda la arquitectura, el tokenizador y la ventana de contexto del modelo base de Meta, y que su licencia efectiva queda sujeta a la licencia de Llama 2, no a una licencia propia declarada.

Su relevancia practica es limitada y muy especifica: sirve como artefacto de investigacion para experimentos de ajuste con PEFT sobre NLI, y como ejemplo de pipeline de entrenamiento por etapas. Con 26 descargas y 0 likes, es un modelo de bajo perfil sin validacion externa ni resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama-2-7B |
| Parametros totales | no disponible (el adaptador ocupa ~0,5 GB; el modelo base tiene 6.738 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el repositorio (el modelo base Llama-2-7B soporta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion se aplicaria al modelo base) |
| Idiomas soportados | no disponible (el nombre del repositorio sugiere entrenamiento en ingles) |
| Licencia | no disponible en el repositorio (el modelo base Llama-2 esta sujeto a la Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango, distribuido en formato PEFT (libreria peft, version de framework 0.21.0) y almacenado en safetensors. No contiene pesos completos: se aplica sobre las proyecciones del transformer Llama-2-7B, que es un decoder-only denso con 32 capas, 4.096 dimensiones ocultas y 32 cabezas de atencion, con RoPE y atención causal estandar.

No se dispone de informacion sobre el dataset exacto, el numero de tokens de entrenamiento, la composicion del corpus, el rango LoRA, el alpha, la tasa de aprendizaje ni si hubo etapas posteriores de alineacion (RLHF/DPO). El identificador "stage1" sugiere un entrenamiento por fases, y "en_10000" apunta a un subconjunto de 10.000 ejemplos en ingles, presumiblemente del corpus XNLI, pero esto no esta confirmado en la model card. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto condicionada por el modelo base Llama-2-7B, con el sesgo inducido por el ajuste en NLI.
- Clasificacion de pares de frases en tres etiquetas (implicacion, contradiccion, neutral) si el ajuste se ha realizado efectivamente sobre XNLI, aunque el pipeline declarado es text-generation y no text-classification.
- Razonamiento de inferencia natural en ingles, limitado al subconjunto de entrenamiento.
- No hay evidencia de soporte de tool calling ni de function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el nombre del repositorio indica entrenamiento solo en ingles.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Experimentacion academica en NLI: el adaptador permite reproducir o comparar un ajuste LoRA de primera etapa sobre 10.000 ejemplos en ingles, util como linea base en articulos sobre PEFT.
- Docencia de PEFT: sirve como ejemplo real de adaptador LoRA pequeno (0,5 GB) para demostrar carga, fusion y evaluacion con la libreria peft.
- Pruebas de pipelines de evaluacion: al ser un artefacto ligero, se puede integrar en suites de test que verifiquen el correcto funcionamiento de un flujo de inferencia con adaptadores.
- Analisis de olvido catastrofico: permite estudiar como un ajuste breve sobre NLI afecta a las capacidades generativas del modelo base, comparando salidas antes y despues de aplicar el adaptador.
- Prototipado de clasificacion de pares de frases: si el ajuste es correcto, se puede usar para etiquetar pares de premisa-hipotesis en ingles en entornos de investigacion con datos controlados.
- Estudio de sesgos inducidos por datos: al conocer el origen probable (XNLI en ingles), facilita analisis de como un corpus de NLI introduce sesgos en las respuestas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma ~0,5 GB; el modelo base Llama-2-7B requiere aproximadamente 14 GB en FP16, 8-9 GB en cuantizacion de 8 bits y 4-5 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en FP16 con holgura; RTX 4090 (24 GB) suficiente para FP16 sin batch grande.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 y en RTX 3060/4060 Ti (8-16 GB) con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM y TGI para servido (requieren fusion previa del adaptador o soporte de LoRA); llama.cpp/Ollama solo tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; dependen enteramente del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WijewardhanaNT/xnli_stage1_en_10000 | Adaptador LoRA sobre 7B | no disponible (base 4.096) | Adaptador PEFT | no disponible | Hugging Face, 26 descargas |
| meta-llama/Llama-2-7b-hf | 6.738 M | 4.096 | Modelo base denso | Llama 2 Community License | Hugging Face, ampliamente usado |
| Adaptadores NLI publicos sobre Llama-2 | variable | 4.096 | Adaptador PEFT | variable | Hugging Face |
| Modelos NLI dedicados (p. ej. DeBERTa-v3 fine-tuned en MNLI) | 86-435 M | 512 | Encoder | MIT/Apache-2.0 en la mayoria | Hugging Face |

No se dispone de datos de rendimiento del modelo para una comparacion cuantitativa; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es una plantilla sin rellenar; no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- Licencia no declarada en el repositorio; el uso comercial queda condicionado por la Llama 2 Community License del modelo base, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales y obligaciones de atribucion).
- Riesgo alto de alucinacion y de comportamiento impredecible, ya que no hay evaluacion publicada del adaptador.
- El ajuste en NLI puede degradar capacidades generativas generales del modelo base (olvido catastrofico) sin que se haya medido.
- Posible sobreajuste al subconjunto de 10.000 ejemplos en ingles; generalizacion a otros dominios o idiomas no verificada.
- El pipeline declarado (text-generation) no coincide con la tarea aparente (NLI/clasificacion), lo que puede provocar un uso incorrecto en produccion.
- No apto para produccion sin una evaluacion propia previa: sin benchmarks, sin model card y con 26 descargas, no hay evidencia de calidad.
- Sesgos heredados de Llama-2 y del corpus XNLI, no documentados ni mitigados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WijewardhanaNT/xnli_stage1_en_10000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Dataset XNLI (referencia probable, no confirmada): https://huggingface.co/datasets/facebook/xnli
