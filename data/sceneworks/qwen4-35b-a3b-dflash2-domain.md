# SceneWorks/qwen4-35b-a3b-dflash2-domain

## Resumen

SceneWorks/qwen4-35b-a3b-dflash2-domain es un checkpoint de borrador (draft) para decodificación especulativa, no un modelo generativo completo. Se trata de un DFlash2 adaptado por dominio mediante LoRA y destilado a partir de un modelo profesor de la familia Qwen4, orientado a dos cargas de trabajo concretas de SceneWorks: un descriptor estructurado en JSON (`describer_json`) y una expansión de prompts (`h3_expand`). El autor es SceneWorks y la licencia es Apache-2.0.

El modelo parte del borrador base `RadixArk/Qwen4-35B-A3B-Dflash2` y aplica una LoRA de rango 24 sobre 47 módulos, que posteriormente se fusiona en los pesos BF16 del borrador. El resultado es un artefacto de 395.158.784 parámetros (unos 0,8 GB en safetensors), pensado para acelerar la generación del modelo objetivo Qwen4-35B-A3B en escenarios de dominio específico mediante block-drafting.

Su relevancia es acotada pero técnica: no es un modelo para uso general, sino una pieza de infraestructura de inferencia que mejora la tasa de aceptación de tokens especulativos en dominios estructurados. Cualquier evaluación debe hacerse emparejándolo con el modelo objetivo correspondiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash2 (block-draft) sobre familia Qwen4 |
| Parámetros totales | 395.158.784 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es un borrador de decodificación especulativa de tipo DFlash2, un esquema de block-drafting que propone bloques de tokens candidatos para que el modelo objetivo los verifique. Sobre el borrador base se aplicó una adaptación LoRA con rango 24, alpha 48,0 y dropout 0,05, envolviendo y fusionando 47 módulos. Los parámetros entrenables fueron 5.449.728 en float32, sin autocast a BF16, con 4 épocas, learning rate 8e-05 y weight decay 0,04.

La destilación combina una pérdida KL (peso 0,85, temperatura 1,0) con una pérdida de entropía cruzada (peso 0,15), además de una pérdida de selector (peso 0,25), decaimiento posicional de 0,85, stride de ventana 3 y hasta 64 ventanas por muestra. El profesor fue `SceneWorks/qwen4-35b-a3b-heretic-candle` en la revisión `9a1d3dffbce02341d25fde2cd36f4ce930945864`. El conjunto de entrenamiento es muy reducido: 56 muestras de entrenamiento y 8 de validación, todas del dominio `describer_json` según los registros de validación por dominio.

## Capacidades

- Generación de borradores de tokens (block-draft) para decodificación especulativa sobre modelos Qwen4.
- Aceleración de inferencia en cargas de trabajo de dominio estructurado (`describer_json`).
- Soporte declarado para expansión de prompts (`h3_expand`), aunque la validación registrada solo cubre `describer_json`.
- No es un modelo de chat, razonamiento, código o matemáticas por sí mismo: requiere el modelo objetivo para producir salidas finales.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Aceleración de pipelines de descripción JSON estructurada: emparejar el borrador con el modelo objetivo Qwen4 para reducir la latencia en la generación de salidas JSON, aprovechando la adaptación específica al dominio `describer_json`.
- Servicio de inferencia de bajo coste en producción: al ser un borrador de 0,8 GB, puede cargarse junto al modelo objetivo en la misma GPU sin un coste de memoria significativo.
- Despliegue en entornos con presupuesto de VRAM ajustado: el reducido tamaño del borrador permite reservar la mayor parte de la memoria para el modelo objetivo.
- Expansión de prompts en flujos creativos: uso previsto para `h3_expand`, aunque sin métricas de validación publicadas para ese dominio.
- Investigación en decodificación especulativa: sirve como ejemplo reproducible de destilación por dominio de un borrador DFlash2 con LoRA fusionada.
- Evaluación comparativa de borradores: permite medir la tasa de aceptación de prefijos frente al borrador base en dominios estructurados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son métricas internas de validación de la destilación sobre 8 muestras del dominio `describer_json`:

| Métrica | Baseline | Mejor época (4) |
|---|---|---|
| distill_loss | 3,1578 | 2,6545 |
| kl_loss | 3,1107 | 2,6055 |
| ce_loss | 3,4247 | 2,9322 |
| selector_loss | 2,0531 | 1,6886 |
| pos0_acc | 0,7109 | 0,7402 |
| accepted_prefix | 1,6094 | 1,9160 |

## Requisitos de hardware

- VRAM estimada para el borrador: en torno a 0,8 GB en BF16 (395 M de parámetros); no se dispone de cifras para cuantizaciones alternativas.
- El borrador debe convivir con el modelo objetivo Qwen4-35B-A3B, cuyo peso domina el consumo de memoria.
- GPU recomendadas: no disponibles de forma específica; el borrador por sí solo cabe en cualquier GPU consumer con al menos 2 GB libres.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este artefacto concreto.
- Latencia y throughput: no disponibles; la mejora depende de la tasa de aceptación del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia |
|---|---|---|---|---|
| SceneWorks/qwen4-35b-a3b-dflash2-domain | 395 M | no disponible | Borrador especulativo adaptado a dominio | Apache-2.0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Borrador especulativo base | Apache-2.0 |
| SceneWorks/qwen4-35b-a3b-heretic-candle | no disponible | no disponible | Modelo objetivo/profesor | Apache-2.0 |

No se dispone de datos de rendimiento comparativo entre estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo Qwen4 no produce salidas utilizables.
- Entrenamiento con solo 56 muestras y 8 de validación; riesgo alto de sobreajuste y de generalización limitada fuera de `describer_json`.
- La validación por dominio solo cubre `describer_json`; `h3_expand` no tiene métricas publicadas.
- El profesor es una variante "heretic" (abliterated), lo que puede transmitir sesgos o comportamientos del profesor al borrador.
- Sin datos de benchmarks estándar ni de evaluación multilingüe.
- Sin información sobre cuantizaciones ni sobre integración con frameworks de serving.
- Aunque la licencia es Apache-2.0, conviene verificar la procedencia (`SOURCE_REVISION.json`) antes de uso comercial en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/qwen4-35b-a3b-dflash2-domain
- Profesor: https://huggingface.co/SceneWorks/qwen4-35b-a3b-heretic-candle
- Borrador base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Procedencia machine-readable: `SOURCE_REVISION.json` en el repositorio del modelo
