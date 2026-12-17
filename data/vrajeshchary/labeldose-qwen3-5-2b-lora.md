# vrajeshchary/LabelDose-Qwen3.5-2B-LoRA

## Resumen

LabelDose es un adaptador LoRA de tipo PEFT desarrollado por el usuario vrajeshchary que se aplica sobre el modelo base Qwen/Qwen3.5-0.8B para resolver excepciones de dosificación renal, hepática y por interacciones CYP/P-gp a partir de etiquetas de medicamentos en formato SPL (Structured Product Labeling) de la FDA. El adaptador transforma fragmentos de etiquetas regulatorias en JSON estricto y verificable, exigiendo evidencia literal del texto fuente y calibrando la abstención mediante una categoría NEED_INFO cuando la información es insuficiente.

El proyecto forma parte de un flujo de trabajo denominado Adaption (Adaptive Data + AutoScientist) y está orientado a investigación en soporte a la decisión clínica (CDS), no a prescripción autónoma. En el momento de la publicación, el adaptador se encuentra en estado `pending_adaption_run`: el entrenamiento LoRA con Adaption está pendiente de una clave de API, por lo que las métricas del adaptador adaptado y de la aplicación completa figuran como no disponibles.

A pesar de ese estado, la ficha incluye resultados de evaluación del modelo base con prompting bien diseñado y de un método determinista basado en expresiones regulares sobre el split de validación (n=342), lo que permite contextualizar el punto de partida antes del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-0.8B tiene aproximadamente 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card advierte que entradas superiores a 8.000 caracteres de extracto SPL deben derivar a NEED_INFO o verificación manual |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (pesos del adaptador y código); CC0-1.0 para los splits de la API openFDA Drug Label |
| Formato de pesos | PEFT/LoRA (safetensors); requiere transformers>=4.57.0, peft>=0.14.0, torch y safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-0.8B (revisión fijada `2fc06364715b967f1860aea9cf38778875588b17`, en bfloat16). La adaptación se realiza mediante el marco Adaption, que combina datos adaptativos y un componente AutoScientist; el adaptador se encuentra en estado `pending_adaption_run`, a la espera de la clave de API necesaria para ejecutar el entrenamiento. La inferencia está configurada con `use_kernels=False`, `enable_thinking=False`, `do_sample=False` y `max_new_tokens=512`.

Los datos provienen de la API openFDA Drug Label (licencia CC0-1.0): 2.017 extractos reales de SPL procedentes de 211 raíces genéricas únicas. Los controles de fuga incluyen 38 identificadores de sonda de descubrimiento excluidos, 8 raíces de sonda excluidas, 0 solapamientos de raíces genéricas entre splits y 0 solapamientos de hash exactos, con verificación `zero_leakage_verified=True`. La auditoría manual reporta 69/69 verificados y una tasa de ruido de etiqueta del 0,00%. Los splits son: train (1.459 filas, 138 raíces), val (342 filas, 30 raíces), showcase (17 filas, 8 raíces) y sealed_test (199 filas, 35 raíces). La suite de casos límite y fallos de producto reporta 47/47 superados, con 36 casos de dominio, 8 familias de dominio y 28 pares emparejados.

## Capacidades

- Resolución de excepciones de dosificación renal, hepática y por interacciones CYP/P-gp a partir de extractos de etiquetas SPL de la FDA.
- Generación de salida en JSON estricto y verificable, con consistencia de esquema del 100% en el método determinista evaluado.
- Exigencia de evidencia literal del texto fuente (`verbatim_evidence_span`) para respaldar cada decisión.
- Abstención calibrada mediante la categoría NEED_INFO cuando la información es insuficiente o ambigua.
- Razonamiento de un solo paso orientado a extracción y normalización de dosis ajustadas.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think desactivadas en la configuración de inferencia).

## Casos de uso

- Auditoría de etiquetas regulatorias: el modelo puede revisar extractos SPL de la FDA y devolver un JSON con la excepción de dosificación identificada y el fragmento literal que la respalda, lo que facilita la trazabilidad en revisiones farmacéuticas.
- Soporte a farmacéuticos ambulatorios: como herramienta de investigación en CDS, permite consultar rápidamente ajustes renales o hepáticos y marcar como NEED_INFO los casos que requieren revisión manual.
- Verificación de interacciones CYP/P-gp: el modelo extrae de la etiqueta las advertencias de interacción y las normaliza en un esquema consistente para su integración en sistemas de farmacia.
- Generación de conjuntos de datos etiquetados: los extractos de openFDA y las salidas JSON pueden servir para construir corpus de entrenamiento o evaluación en NLP clínico.
- Evaluación de robustez contrafactual: los pares de inversión (flip pairs) y de invariancia permiten medir si el modelo cambia su decisión ante ediciones mínimas del texto, útil en validación de sistemas clínicos.
- Control de calidad de pipelines de extracción: el modelo puede compararse frente a métodos deterministas basados en regex para detectar falsos positivos o falsos negativos en la extracción de dosis.
- Investigación en calibración de abstención: la métrica NEED_INFO F1 y la tasa de falsa tranquilidad crítica permiten estudiar cómo mejorar la abstención en modelos pequeños.

## Benchmarks y rendimiento

Los resultados disponibles corresponden al split de validación (n=342, 30 raíces genéricas únicas) y comparan el modelo base con prompting bien diseñado frente a un método determinista simple. El adaptador LoRA adaptado y la aplicación completa figuran como `pending_adaption_run`.

| Condición | Decision Exact Match | Adjusted Dose Match | Strict JSON | Evidence Grounded | Schema Consistency | NEED_INFO F1 | Flip Pair Acc | Invariance Pair Acc | Critical False Reassurance |
|---|---|---|---|---|---|---|---|---|---|
| `simple_domain_method` | 69,59% (238/342) | 30,68% (54/176) | 100,00% | 100,00% | 100,00% | 0,7736 | 14,63% (6/41) | 26,32% (5/19) | 12,80% (16/125) |
| `well_prompted_base` | 42,69% (146/342) | 43,18% (76/176) | 100,00% | 72,22% | 86,84% | 0,0377 | 19,51% (8/41) | 15,79% (3/19) | 0,80% (1/125) |
| `adapted_model` | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run |
| `complete_application` | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run | pending_adaption_run |

Comparación emparejada en validación (`well_prompted_base` frente a `simple_domain_method`, n=342): 56 victorias, 90 empates ambos correctos, 48 empates ambos incorrectos y 148 regresiones; diferencia de decisión de -26,90 pp, de dosis de +12,50 pp, de evidencia fundamentada de -27,78 pp, de NEED_INFO F1 de -73,59 pp, de flip pair de +4,88 pp, de invariancia de -10,53 pp y de falsa tranquilidad crítica de -12,00 pp.

El split sealed_test (199 filas, 35 raíces únicas) permanece congelado a la espera del checkpoint LoRA bloqueado de Adaption.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de aproximadamente 0,8B parámetros, la huella es reducida y cabe con holgura en GPU de consumo.
- GPU recomendadas: no especificadas en la documentación; por tamaño del modelo base, cualquier GPU consumer con al menos 4-6 GB de VRAM sería suficiente en precisión reducida.
- Cabida en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el dato no está confirmado en la model card.
- Opciones de despliegue: el ejemplo canónico usa `transformers>=4.57.0` y `peft>=0.14.0` con `torch` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de configuración: en Windows se recomienda `use_kernels=False` y `enable_thinking=False`; el script de inferencia se ejecuta con `HF_HUB_DISABLE_XET=1`.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros adaptadores clínicos o modelos de extracción de etiquetas SPL en la información proporcionada. La única comparación disponible es interna, entre el modelo base con prompting bien diseñado y un método determinista basado en regex sobre el mismo split de validación, cuyos resultados se recogen en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Rendimiento (Decision Exact Match, val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LabelDose (adaptador LoRA) | No disponible (base ~0,8B) | No disponible | Adaptador pendiente de entrenamiento | Apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-0.8B con prompting | ~0,8B | No disponible | 42,69% | Apache-2.0 | Hugging Face |
| Método determinista regex | No aplica | No aplica | 69,59% | No disponible | Código del proyecto |

## Limitaciones y advertencias

- El adaptador LoRA no está entrenado todavía: el estado es `pending_adaption_run` y las métricas del modelo adaptado y de la aplicación completa no están disponibles.
- El modelo base con prompting bien diseñado falla en la calibración de NEED_INFO (F1 = 0,0377) y en precisión de pares contrafactuales (19,51%).
- El método determinista basado en regex muestra un 12,80% de falsa tranquilidad crítica y un 14,63% de precisión en pares de inversión sobre validación.
- Entradas superiores a 8.000 caracteres de extracto SPL o que requieran referencias cruzadas entre múltiples tablas fuera del extracto deben derivar a NEED_INFO o a verificación manual por un farmacéutico.
- El modelo está etiquetado como herramienta de investigación en soporte a la decisión clínica y no como sistema de prescripción autónoma.
- Solo soporta inglés, lo que limita su uso en entornos clínicos en castellano u otros idiomas.
- Riesgo de alucinación en la generación de evidencia literal si el extracto no contiene la información requerida; el mecanismo de abstención NEED_INFO está diseñado para mitigarlo, pero su calibración es deficiente en el modelo base.
- La licencia Apache-2.0 permite uso comercial de los pesos del adaptador, pero el uso clínico real exige validación regulatoria adicional no cubierta por el proyecto.
- No se documentan sesgos específicos más allá de los derivados del corpus openFDA y del modelo base Qwen3.5-0.8B.

## Enlaces

- Hugging Face: https://huggingface.co/vrajeshchary/LabelDose-Qwen3.5-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- API openFDA Drug Label: no se proporciona URL directa en la información disponible
- Paper, blog o demo: no disponibles en la información proporcionada
