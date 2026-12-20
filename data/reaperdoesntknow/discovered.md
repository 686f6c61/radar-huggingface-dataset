# reaperdoesntknow/Discovered

## Resumen

`reaperdoesntknow/Discovered` es un modelo publicado en Hugging Face por el usuario reaperdoesntknow, asociado al sello Convergent Intelligence LLC (Research Division). Los metadatos del Hub indican 54.657.008 parámetros totales, un repositorio de 0,7 GB en formato safetensors y una librería de transformers. Las etiquetas del repositorio apuntan a un ajuste fino supervisado (SFT) mediante TRL, con referencias a métricas MoA y compatibilidad con endpoints.

La model card es la plantilla por defecto de Hugging Face, con casi todos los campos marcados como "[More Information Needed]". La única sección con contenido propio es "Discrepancy Calculus Foundation", que sitúa al modelo dentro de un marco teórico denominado Discrepancy Calculus (DISC), una aproximación de teoría de la medida para analizar la brecha entre la salida esperada y la observada durante el entrenamiento. El autor cita trabajos previos de su propio portafolio ("Structure Over Scale", "Three Teachers to Dual Cognition") y un documento fundacional con DOI.

Por su tamaño (~54,7 M de parámetros) y su empaquetado, el modelo es de escala pequeña y encaja en el rango de modelos ligeros ajustables en GPU de consumo. La ausencia de documentación técnica, licencia explícita y resultados de evaluación limita seriamente su uso en producción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `transformers`; no se detalla si es transformer denso, MoE u otra) |
| Parametros totales | 54.657.008 (~54,7 M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,7 GB |
| Etiquetas | trl, sft, convergentintel, moa_metric, arxiv:1910.09700, endpoints_compatible, region:us |
| Descargas / likes | 303 / 0 |
| Fecha de creacion | 2026-03-09 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. Los metadatos solo indican que se sirve a través de `transformers` y que el repositorio contiene pesos en `safetensors`. El número de parámetros (54.657.008) sugiere un modelo pequeño, pero no se especifica el tipo de bloque (atención estándar, atención lineal, SSM, híbrido) ni la dimensión de capas, cabezas o vocabulario.

Las etiquetas `trl` y `sft` indican que el modelo se ha sometido a un ajuste fino supervisado con la librería TRL de Hugging Face. No se detallan el dataset de entrenamiento, el número de tokens, la composición del corpus, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. El autor menciona en la model card un marco propio, Discrepancy Calculus (DISC), con conceptos como "operador de discrepancia", "jump sets" y "ghost imprinting", pero no se aportan hiperparámetros ni curvas de entrenamiento que permitan reproducir o verificar el procedimiento.

## Capacidades

- Generación de texto: capacidad esperable por el tipo de modelo, pero no documentada ni evaluada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo "thinking" o etiquetas think: no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el repositorio puede desplegarse en Hugging Face Inference Endpoints, aunque no se documenta el contrato de la API.

## Casos de uso

- Experimentación académica con el marco DISC: el modelo puede servir como banco de pruebas para investigar los conceptos de discrepancia, jump sets y ghost imprinting descritos por el autor, siempre que se reproduzcan los experimentos con datos propios.
- Ajuste fino supervisado adicional: al ser un modelo pequeño (~54,7 M) y estar empaquetado con TRL, puede reentrenarse en una GPU de consumo para tareas concretas de clasificación o generación de texto corto.
- Prototipado de pipelines de transformers: su tamaño reducido permite integrarlo en pruebas de integración de código que use la API de `transformers` sin requerir hardware de gama alta.
- Evaluación de robustez y alucinación: útil como caso de estudio para medir cómo se comporta un modelo sin documentación ni evaluación publicada antes de llevarlo a producción.
- Docencia y formación: adecuado para demostrar el flujo completo de carga, inferencia y ajuste con TRL en un entorno controlado.
- Comparación de metodologías de entrenamiento: puede emplearse como referencia en estudios que comparen SFT estándar frente a enfoques propios del autor, siempre que se publiquen los datos y las métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamaño (~54,7 M de parámetros), en fp16 ocuparía aproximadamente 110 MB de pesos; en fp32, unos 220 MB. Estas cifras son estimaciones basadas en el recuento de parámetros, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería poder cargarlo.
- GPU de consumo: previsiblemente cabe en tarjetas consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090, etc.), aunque no hay confirmación del autor.
- Opciones de despliegue: `transformers` (librería declarada) y, según la etiqueta `endpoints_compatible`, Hugging Face Inference Endpoints. No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa. No hay evidencia de soporte para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable. El modelo pertenece a la categoría de modelos pequeños (~50 M de parámetros) ajustados con SFT, pero carece de licencia, idiomas declarados y benchmarks, por lo que cualquier comparación con alternativas como modelos pequeños de la familia GPT-2, distilbert o modelos de ~50-100 M de parámetros sería especulativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Benchmarks |
|---|---|---|---|---|---|
| reaperdoesntknow/Discovered | 54,7 M | no disponible | no disponible | Hugging Face | no disponible |
| Alternativas de ~50-100 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos ni evaluación de subgrupos.
- Riesgo de alucinación: no evaluado. Al no haber benchmarks ni ejemplos de uso, no puede descartarse un comportamiento degenerado o incoherente.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no está especificada en el repositorio. Sin licencia explícita, el uso comercial queda en una zona legal ambigua y no debería asumirse permitido.
- Model card incompleta: la mayoría de secciones son la plantilla por defecto con "[More Information Needed]", por lo que no hay garantía de que el modelo haya sido validado más allá del ajuste SFT.
- Marco teórico no verificado: las referencias a Discrepancy Calculus y a trabajos previos del autor no cuentan con revisión por pares conocida en la información disponible.
- Repositorio con 0 likes y bajo número de descargas (303), lo que sugiere escasa adopción y validación comunitaria.
- No se publican pesos cuantizados ni scripts de inferencia, lo que añade fricción para integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Documento DISC citado en la model card: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Trabajo previo citado: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Trabajo previo citado: https://huggingface.co/reaperdoesntknow/DualMind_Me (enlace truncado en la model card)
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Referencia metodológica citada (Machine Learning Impact calculator): https://mlco2.github.io/impact#compute
- Articulo citado por la model card: https://arxiv.org/abs/1910.09700
