# reaperdoesntknow/Discovered

## Resumen

Discovered es un checkpoint de 54.657.008 parámetros (~54,7 M) publicado en Hugging Face por el usuario reaperdoesntknow, que lo integra en el portafolio de la "Research Division" de Convergent Intelligence LLC bajo el marco teórico denominado Discrepancy Calculus (DISC). El modelo se distribuye con la librería `transformers` en formato safetensors y ocupa 0,7 GB en el repositorio, lo que indica pesos en precisión alta (fp32) para un modelo de este tamaño.

La model card no documenta el uso previsto, los datos de entrenamiento ni los idiomas; las únicas pistas sobre su construcción son los tags `trl`, `sft`, `convergentintel`, `moa_metric` y `endpoints_compatible`, que apuntan a un ajuste supervisado con la librería TRL y a un uso orientado a endpoints compatibles. El modelo fue creado en marzo de 2026, con la última actualización en diciembre de 2026, y acumula 297 descargas y 0 likes.

Su relevancia es limitada y de tipo experimental: no hay benchmarks, licencia ni idiomas declarados, de modo que solo resulta evaluable como objeto de estudio del marco DISC o como punto de partida para experimentación propia. No hay datos suficientes para recomendarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de tipo transformer compatible con `transformers`; arquitectura concreta no documentada) |
| Parametros totales | 54.657.008 (~54,7 M, segun metadatos del Hub) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; al tratarse de un modelo de ~55 M en safetensors de 0,7 GB, es cuantizable a 8 y 4 bits con herramientas estándar (no documentado por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card deja el campo como "More Information Needed") |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura: el repositorio se etiqueta como `transformers` y la model card es la plantilla automática de Hugging Face, con todos los apartados marcados como "More Information Needed". Con 54.657.008 parámetros y 0,7 GB de tamaño de repositorio, el checkpoint se ajusta a pesos de 32 bits, lo que sugiere un modelo pequeño de tipo transformer, aunque no se puede confirmar tipo, número de capas, dimensión oculta ni cabezas de atención.

Sobre el entrenamiento, los tags `sft` y `trl` indican un ajuste supervisado con la librería TRL; el tag `convergentintel` remite al citado marco Discrepancy Calculus, descrito por el autor como un enfoque de teoría de la medida sobre la brecha entre el comportamiento esperado y el observado, con conceptos como "operador de discrepancia", "jump sets" y "ghost imprinting". No se aportan datos sobre volumen de tokens, composición del dataset, uso de DPO/RLHF, hiperparámetros ni hardware de entrenamiento. El tag `moa_metric` aparece sin explicación adicional en la información disponible.

## Capacidades

- Generación de texto autoregresiva mediante `transformers` (capacidad inferida del pipeline estándar; no documentada explícitamente).
- Ajuste supervisado con TRL como procedencia declarada, lo que apunta a kemampuan de seguimiento de instrucciones básico, sin evidencia documentada.
- Compatibilidad con endpoints (`endpoints_compatible`), es decir, despliegue mediante infraestructura de Hugging Face Endpoints.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso de agentes: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades de visión, audio o modo "thinking": no disponibles.

## Casos de uso

- Experimentación con el marco Discrepancy Calculus: el checkpoint sirve como artefacto de partida para reproducir o ampliar los experimentos del autor sobre métricas de discrepancia entre salida esperada y observada.
- Pruebas de ajuste supervisado con TRL en entornos educativos: por su tamaño (~55 M) y formato safetensors, permite ejecutar un ciclo completo de SFT en CPU o en una única GPU consumer para validar pipelines de entrenamiento.
- Cliente ligero de endpoints compatibles: los tags `endpoints_compatible` y `endpoints_compatible` (junto con `transformers`) permiten usarlo como cliente de prueba en integraciones que hablan el protocolo de inferencia de Hugging Face.
- Benchmarking de herramientas de cuantización: un modelo de 0,7 GB en fp32 permite medir tamaño, latencia y pérdida de calidad al convertir a 8 y 4 bits con llama.cpp o similar.
- Evaluación de despliegue en hardware limitado: sirve para validar cadenas de despliegue (vLLM, TGI, Ollama) y medir requisitos reales de memoria antes de escalar a modelos mayores.
- Auditoría de riesgos en modelos sin documentación: este checkpoint es un caso de estudio útil para practicar procedimientos de evaluación de modelos de los que no se conocen datos de entrenamiento ni licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,22 GB en fp32 (54,7 M de parámetros), ~0,11 GB en fp16/bf16 y ~0,06 GB en int8, si se aplica cuantización (cifras derivadas del conteo de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para este tamaño; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual, incluso integradas, y en Raspberry Pi y similares con suficiente RAM.
- Opciones de despliegue: `transformers` directamente, Hugging Face Endpoints (el tag `endpoints_compatible` lo indica), y, previsiblemente, llama.cpp u Ollama tras conversión a GGUF; vLLM y TGI son compatibles nominalmente con transformers, pero no hay confirmación de soporte para esta arquitectura concreta.
- Latencia y throughput: no disponibles. Para ~55 M de parámetros se esperan decenas de miles de tokens por segundo en una GPU moderna y cientos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

No se han encontrado modelos comparables con especificaciones verificables en la información disponible. El checkpoint no declara arquitectura base ni modelo del que se haya fine-tuneado, lo que impide emparejarlo con alternativas de la misma familia o tamaño.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reaperdoesntknow/Discovered | 54,7 M | No disponible | No disponible | Hub de Hugging Face (297 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso de uso comercial ni redistribución; el campo figura como no disponible en la model card.
- Idiomas no declarados: se desconoce si el modelo se entrenó en inglés, castellano u otros; no hay garantía de calidad en ningún idioma.
- Sin benchmarks ni evaluación: no existe ninguna métrica publicada que permita estimar calidad, tasa de alucinación o capacidad de seguimiento de instrucciones.
- Model card vacía: al tratarse de una plantilla autogenerada, no hay información sobre datos de entrenamiento, composición del dataset ni sesgos potenciales.
- Tamaño muy reducido (~55 M de parámetros): es esperable un razonamiento limitado, contexto corto y baja capacidad de código o matemáticas, aunque esto no está contrastado con mediciones.
- Origen experimental: el marco DISC es una teoría propia del publicante sin validación externa documentada en la información disponible; conviene tratarlo como hipótesis de trabajo y no como garantía de comportamiento.
- Riesgo de alucinación: no cuantificado; en modelos de este tamaño sin evaluación pública debe asumirse alto.
- No apto para producción sin evaluación previa: sin licencia, idiomas ni métricas, cualquier integración en sistemas reales conlleva riesgo legal y de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento del marco DISC: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento citado "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento citado "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Me
- Paper de referencia de la calculadora de emisiones: https://arxiv.org/abs/1910.09700 (Lacoste et al., 2019)
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact#compute
