# Sec365/sec365-juridico-pt

## Resumen

`Sec365/sec365-juridico-pt` es un paquete de adaptadores y modelos fine-tuneados para clasificación de textos judiciales brasileños en portugués, publicado por Sec365 (SEC365 Tecnología en Ciberseguridad Ltda.) junto con investigadores de la Universidade Federal do Pará y la Universidade Federal Rural da Amazônia. Lo relevante de este repositorio es que no contiene un único modelo, sino una familia de variantes que incluye adaptadores LoRA/QLoRA sobre Qwen3.5-27B, Qwen2.5-7B y Phi-3.5-mini, además de fine-tunes completos de BERTimbau-large, junto con un enrutador de especialistas (`router/`) y adaptadores auxiliares para dominio general, laboral, lógica y lógica con árbol de pensamientos.

El paquete cubre dos tareas concretas sobre procesos públicos de los tribunales TRF1, TJPA y STJ: predicción de la dirección de mérito (`merit_direction`, 4 clases de tendencia) y predicción de encerramiento procesal (`process_closure_prediction`). El entrenamiento se realizó con una ventana de 365 días de historial procesal (`H=365`), dividiendo la evaluación de forma temporal y también por tribunal (`court`), con 6.000 procesos de entrenamiento y aproximadamente 6.824 de test temporal.

Su relevancia es limitada pero específica: es un ejemplo de despliegue aplicado de clasificación jurídica en portugués con evaluación rigurosa por partición temporal y por tribunal, y con métricas detalladas (accuracy, balanced accuracy, f1-macro, MCC y matriz de confusión). No obstante, los resultados publicados son moderados y la licencia no permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paquete mixto: LoRA/QLoRA sobre LLM decoder-only (Qwen3.5-27B, Qwen2.5-7B, Phi-3.5-mini) y fine-tune completo de BERT encoder (BERTimbau-large) |
| Parámetros totales | No disponible como cifra conjunta; el repositorio incluye adaptadores de 27B, 7B y Phi-3.5-mini, más BERTimbau-large (tamaño total del repo: 7,5 GB) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Ventana de historial procesal de H=365 días; longitud de contexto en tokens no disponible |
| Tipos de cuantización | QLoRA en entrenamiento (carga en 4 bits en el ejemplo de uso: `load_in_4bit=True`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Portugués (`pt`) |
| Licencia | cc-by-nc-4.0 (la model card menciona Apache-2.0 en adaptadores y bases, pero la etiqueta de licencia del repositorio es cc-by-nc-4.0) |
| Formato de pesos | safetensors (repositorio gestionado con PEFT/LoRA y pesos de BERT en subcarpetas) |

## Arquitectura y entrenamiento

El paquete combina dos familias de arquitecturas. Por un lado, adaptadores LoRA de rango `r=16` y `alpha=32` sobre modelos causales de Alibaba (Qwen3.5-27B y Qwen2.5-7B) y de Microsoft (Phi-3.5-mini), entrenados con QLoRA en una NVIDIA RTX 5090. Por otro, fine-tunes completos sobre BERTimbau-large (encoder de `neuralmind` orientado a clasificación de secuencias). Cada familia tiene variantes por partición de evaluación (`temporal` y `court`, esta última por tribunal) y por tarea (`merito` y `encerramento`), además de variantes de entrada `xDatas_ctK` (fechas más códigos) y `xTermK_xDatas` (términos más fechas), en la variante `trajetoria` con trayectoria procesal completa.

El protocolo `rev8_v2` utiliza 6.000 procesos de entrenamiento, unos 6.824 de test temporal, semillas separadas para entrenamiento, datos y evaluación (42/7/123), y evalúa con accuracy, balanced accuracy, f1-macro, MCC y matriz de confusión. La inferencia generativa se midió en aproximadamente 0,27 s por ítem. Existe además un `router/` con `router.pt` y `router_meta.json` que enruta la consulta entre especialistas (`expert-general`, `labor`, `logic`, `logic-tot`), aunque la model card no describe el mecanismo de enrutamiento ni si se trata de un clasificador ligero o de un modelo de decisión aprendido.

No se documentan datos sobre número de tokens de entrenamiento, composición del dataset más allá de la procedencia (TRF1, TJPA, STJ), ni si hubo RLHF o DPO. El paquete se limita a clasificación, no a generación abierta, aunque las variantes sobre LLM produzcan una respuesta generativa restringida a la etiqueta.

## Capacidades

- Clasificación de textos judiciales brasileños en dos tareas: dirección de mérito (`merit_direction`, 4 clases) y predicción de encerramiento procesal (`process_closure_prediction`).
- Procesamiento de historial procesal de 365 días con variantes que incorporan fechas, códigos y términos.
- Enrutamiento entre especialistas de dominio (general, laboral, lógica y lógica con árbol de pensamientos) mediante el componente `router/`.
- Evaluación robusta por partición temporal y por tribunal, lo que permite medir la transferencia entre jurisdicciones.
- Uso vía `transformers` + `peft` para adaptadores LoRA y vía `transformers` para los fine-tunes BERT.
- Capacidad de inferencia en una sola GPU consumer de gama alta (RTX 5090) con carga en 4 bits.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas o pensée extendido. El nombre `logic-tot` sugiere lógica con árbol de pensamientos, pero no se detalla su motor.

## Casos de uso

- **Análisis masivo de procesos judiciales públicos**: clasificar automáticamente miles de resoluciones de TRF1, TJPA y STJ en función de la dirección de mérito, usando las variantes `merito` con partición `court` para minimizar el sesgo por tribunal.
- **Predicción de encerramiento procesal**: estimar la probabilidad de cierre de un proceso a partir de su historial de 365 días con las variantes `encerramento` (Phi-3.5-mini o BERTimbau-large, las familias con mejores números en `temporal`).
- **Priorización de expedientes**: usar las predicciones de mérito y encerramiento para ordenar una cola de revisión en un juzgado o gabinete, derivando primero los casos de mayor riesgo o proximidad de cierre.
- **Investigación académica en NLP jurídico en portugués**: servir como punto de partida para estudiar transferencia temporal (entre periodos) y transferencia por tribunal, dado que el repo publica explícitamente particiones `temporal` y `court`.
- **Pruebas de concepto de enrutamiento de especialistas**: integrar el `router/` en una arquitectura de clasificación en cascada que derive consultas a especialistas laborales, generales o lógicos según la naturaleza del proceso.
- **Auditoría de modelos jurídicos**: las métricas publicadas (incluido MCC y matriz de confusión) permiten usar el paquete como referencia en estudios de sesgo o de degradación por cobertura temporal.
- **Integración en pipelines de revisión humana**: usar la inferencia en ~0,27 s/ítem para generar candidatos de etiqueta sobre grandes volúmenes de expedientes y enviar los casos de baja confianza a revisión manual.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre test, mejores semillas por familia:

| Modelo | Tarea | Split | acc | balanced_acc | f1-macro | MCC |
|---|---|---|---|---|---|---|
| Qwen3.5-27B LoRA s123 | merito | temporal | 0,399 | 0,492 | 0,401 | 0,265 |
| Qwen3.5-27B LoRA s123 | merito | court | 0,505 | no disponible | 0,208 | no disponible |
| Qwen2.5-7B LoRA s123 | merito | temporal | 0,399 | no disponible | 0,400 | no disponible |
| Qwen2.5-7B LoRA s7 | merito | court | 0,391 | no disponible | 0,270 | no disponible |
| Phi-3.5-mini LoRA s123 | merito | temporal | 0,388 | no disponible | 0,385 | no disponible |
| Phi-3.5-mini LoRA s123 | merito | court | 0,455 | no disponible | 0,238 | no disponible |
| Phi-3.5-mini LoRA s7 | encerramento | temporal | 0,790 | no disponible | 0,785 | no disponible |
| Phi-3.5-mini LoRA s7 | encerramento | court | 0,310 | no disponible | 0,289 | no disponible |
| BERTimbau-large s42 | encerramento | temporal | 0,790 | no disponible | 0,785 | no disponible |
| BERTimbau-large s123 | encerramento | court | 0,687 | no disponible | 0,520 | no disponible |
| BERTimbau-large s42 | merito | temporal | 0,393 | no disponible | 0,396 | no disponible |
| BERTimbau-large s123 | merito | court | 0,442 | no disponible | 0,207 | no disponible |

Detalle adicional: en `qwen27b temporal s123`, la pérdida de entrenamiento fue 0,094, el número de test 6.824 y la distribución de clases 0/1/2/3 fue 794/567/3126/1513, con MCC 0,2646 (logit 0,2656).

Observación: la accuracy elevada de `encerramento` en `temporal` (0,790) coincide con la fuerte descompensación de clases, de modo que conviene interpretarla junto al f1-macro (0,785) y a la métrica por clase.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma directa; el repo ocupa 7,5 GB en disco. Para los adaptadores LoRA, la VRAM depende del modelo base (Qwen3.5-27B en 4 bits es el caso más exigente; Qwen2.5-7B y Phi-3.5-mini son mucho más ligeros). BERTimbau-large es el componente menos exigente.
- **GPU hechas para el entrenamiento**: NVIDIA RTX 5090, según la model card.
- **Cabe en GPU consumer**: sí, al menos en RTX 5090 con carga en 4 bits para Qwen3.5-27B; el resto de variantes requiere menos. No se especifican requisitos mínimos para GPUs consumer de gama media.
- **Opciones de despliegue**: `transformers` con `peft` (adaptadores LoRA) y `transformers` con `AutoModelForSequenceClassification` (BERT). No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia**: aproximadamente 0,27 s por ítem en inferencia generativa (condiciones no especificadas; presumiblemente la misma RTX 5090 del entrenamiento). Throughput no disponible.

## Comparativa con modelos similares

El repositorio no cita alternativas directas de clasificación jurídica en portugués con la misma partición temporal/court, por lo que la comparativa se limita a las familias internas y a los modelos base usados.

| Modelo | Tarea principal | Parámetros | Contexto | Mejor acc (temporal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-27B LoRA (Sec365) | merito | 27B base + adaptador r=16 | H=365 días | 0,399 | cc-by-nc-4.0 en el repo | HF (carpeta `adapters/`) |
| Qwen2.5-7B LoRA (Sec365) | merito | 7B base + adaptador r=16 | H=365 días | 0,399 | cc-by-nc-4.0 en el repo | HF (carpeta `adapters/`) |
| Phi-3.5-mini LoRA (Sec365) | encerramento | Phi-3.5-mini base + adaptador | H=365 días | 0,790 | cc-by-nc-4.0 en el repo | HF (carpeta `adapters/`) |
| BERTimbau-large (Sec365) | encerramento / merito | BERT large | H=365 días | 0,790 (encerr.) | cc-by-nc-4.0 en el repo | HF (carpeta `bert/`) |

Fuera de este paquete no se han identificado comparables publicados en la información disponible.

## Limitaciones y advertencias

- **Licencia no comercial**: la etiqueta del repositorio es cc-by-nc-4.0, lo que impide su uso comercial sin permiso adicional. La model card menciona Apache-2.0 para los adaptadores, pero hay contradicción entre licencia del repositorio y texto de la model card, lo que debe resolverse antes de cualquier despliegue.
- **Rendimiento moderado en mérito**: accuracy en torno a 0,40 y MCC de 0,265 en el mejor caso, lo que indica capacidad limitada para la tarea de dirección de mérito.
- **Degradación por tribunal**: en `encerramento` court, Phi-3.5-mini cae a 0,310 de accuracy frente a 0,790 en temporal; BERTimbau-large mantiene 0,687, pero la brecha es amplia. No debe asumirse generalización entre jurisdicciones.
- **Descompensación de clases**: la distribución 794/567/3126/1513 en ``qwen27b temporal`` implica un sesgo fuerte hacia las clases 2 y 3; la accuracy puede sobreestimar el rendimiento real.
- **Sesgos y PII**: la model card advierte de sesgos y de información personal identificable en los datos de entrenamiento (procesos públicos).
- **No apto para decisiones legales reales**: la model card indica explícitamente la necesidad de validación humana y restringe el uso a investigación.
- **Uso exclusivo en portugués**: solo idioma `pt`, y el dominio es exclusivamente textos judiciales brasileños.
- **Contradicción de licencia**: la etiqueta del repositorio es cc-by-nc-4.0 mientras la model card cita Apache-2.0 para adaptadores y bases; el fuego cruzado es un riesgo jurídico real.
- **Uso en producción**: no hay documentación de pruebas de robustez, calibración ni deriva de datos.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-juridico-pt
- DOI: https://doi.org/10.57967/hf/12702
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Modelo base Phi-3.5-mini: https://huggingface.co/microsoft/Phi-3.5-mini
- Modelo base BERTimbau-large: https://huggingface.co/neuralmind/bert-large-portuguese-cased
- Perfiles de los autores: https://orcid.org/0000-0002-4542-3926, https://orcid.org/0000-0002-7068-8889, https://orcid.org/0009-0006-6665-536X, https://orcid.org/0009-0002-4479-1337, https://orcid.org/0009-0007-7839-0749, https://orcid.org/0009-0004-4840-0932, https://orcid.org/0009-0002-9263-4299, https://orcid.org/0009-0003-2352-5942
