# reaperdoesntknow/Discovered

## Resumen

Discovered es un modelo de lenguaje de aproximadamente 54,7 millones de parametros publicado por el usuario reaperdoesntknow bajo el sello Convergent Intelligence LLC: Research Division. Se distribuye como un checkpoint de tipo transformers en formato safetensors (repo de 0,7 GB) y aparece etiquetado como resultado de un proceso de SFT (supervised fine-tuning) mediante la libreria TRL. La model card es practicamente la plantilla por defecto de Hugging Face sin completar, por lo que la mayor parte de los metadatos (idiomas, licencia, datos de entrenamiento, evaluacion) no estan documentados.

El interes del modelo no reside en su escala —es un modelo diminuto, en el rango de los encoder pequenos o de los transformers de juguete— sino en el marco teorico que el autor declara asociado: el llamado Discrepancy Calculus (DISC), una aproximacion de teoria de la medida al estudio de la brecha entre la salida esperada y la observada durante el entrenamiento. La model card dedica mas espacio a ese marco (operador de discrepancia, jump sets, ghost imprinting) que a las caracteristicas tecnicas del propio checkpoint.

En la practica, se trata de un artefacto de investigacion con muy poca informacion verificable: 317 descargas, cero likes y sin pipeline declarado. Cualquier evaluacion de sus capacidades reales requeriria inspeccionar los pesos y ejecutar pruebas propias, ya que el autor no publica resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parametros totales | 54.657.008 |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a FP16/INT8/GGUF posible pero no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,7 GB |
| Etiquetas declaradas | transformers, safetensors, moa_metric, trl, sft, convergentintel, endpoints_compatible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo: la model card no especifica si es un transformer decoder-only, encoder-only o un hibrido, ni el numero de capas, dimensiones ocultas o cabezas de atencion. El recuento real de parametros (54.657.008) es el unico dato estructural fiable y sugiere un modelo muy pequeno, del orden de los 50-60 millones de parametros, compatible con arquitecturas tipo GPT-2 small o BERT-base reducido.

Respecto al entrenamiento, las etiquetas indican que se aplico SFT con TRL, pero no se documentan el dataset, el numero de tokens, la composicion de los datos, ni si hubo RLHF o DPO adicional. La seccion de hiperparametros de la model card queda como "More Information Needed". El autor menciona en el apartado de Discrepancy Calculus conceptos como el operador de discrepancia, los jump sets y el ghost imprinting, pero no los vincula a decisiones concretas de entrenamiento de este checkpoint, por lo que no es posible verificar su aplicacion real.

## Capacidades

- Generacion de texto: no confirmada ni documentada por el autor.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- La etiqueta `endpoints_compatible` sugiere que el modelo puede servirse a traves de la infraestructura de Inference Endpoints de Hugging Face, pero no implica ninguna capacidad funcional concreta.

## Casos de uso

Dado que las capacidades no estan documentadas, los siguientes escenarios son planteamientos plausibles para un modelo de este tamano, no usos validados:

- Experimentacion academica con el marco DISC: usar el checkpoint como banco de pruebas para reproducir o analizar los conceptos de discrepancia, jump sets y ghost imprinting descritos por el autor.
- Fine-tuning ligero en tareas de clasificacion de texto: con 54,7 M de parametros cabe en una unica GPU de consumo y permite iterar rapido sobre datasets pequenos.
- Prototipado de pipelines de SFT con TRL: sirve como modelo de juguete para validar recetas de entrenamiento antes de escalar a modelos mayores.
- Generacion de texto de baja latencia en entornos con recursos limitados: el tamano reducido permite inferencia en CPU o en GPU integrada, aunque la calidad no esta evaluada.
- Educacion y divulgacion: util para explicar el ciclo completo de publicacion de un modelo en Hugging Face (pesos, model card, etiquetas, endpoints).
- Investigacion sobre modelos pequenos: analisis de sesgos, comportamientos emergentes o estabilidad de entrenamiento en la franja de los 50 M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la seccion de evaluacion sin completar y no hay tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,22 GB solo para pesos (54,7 M x 4 bytes); en FP16, unos 0,11 GB; en INT8, unos 0,055 GB. El repo ocupa 0,7 GB, probablemente por incluir el optimizador o checkpoints intermedios.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta e incluso en iGPU y CPU.
- Opciones de despliegue: transformers con PyTorch, potencialmente llama.cpp u Ollama si se convierte a GGUF (no publicado), y TGI o vLLM aunque su utilidad es marginal a esta escala.
- Latencia y throughput: no disponibles; por tamano, la inferencia deberia ser de milisegundos en GPU y de decenas de milisegundos por token en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Discovered (reaperdoesntknow) | 54,7 M | no disponible | no disponible | Hugging Face, 317 descargas |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face, ampliamente usado |
| DistilBERT (Hugging Face) | 66 M | 512 tokens | Apache 2.0 | Hugging Face, muy extendido |
| Pythia-70M (EleutherAI) | 70 M | 2.048 tokens | Apache 2.0 | Hugging Face, con suite de evaluacion |

La comparacion es aproximada: Discovered no publica contexto, licencia ni evaluacion, por lo que la unica dimension objetivamente comparable es el numero de parametros. Frente a alternativas como GPT-2 small, DistilBERT o Pythia-70M, carece de documentacion y de resultados publicos, lo que limita seriamente su uso fuera de la experimentacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no conocerse el dataset de entrenamiento, no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Riesgo de alucinacion: desconocido, pero en modelos de este tamano la fidelidad factual suele ser baja.
- Limitaciones de contexto o idioma: no se declara ventana de contexto ni idiomas soportados.
- Restricciones de licencia: la licencia no esta especificada, lo que impide determinar si el uso comercial esta permitido. Ante la duda, debe tratarse como no licenciado para produccion.
- Ausencia de evaluacion: no hay benchmarks, ni pruebas de robustez, ni documentacion de seguridad.
- Model card incompleta: la mayoria de las secciones son la plantilla por defecto, lo que sugiere un artefacto de investigacion mas que un modelo listo para uso.
- Marco teorico no verificado: las afirmaciones sobre Discrepancy Calculus no van acompanadas de evidencia experimental en este checkpoint.
- Para produccion: no recomendado sin una evaluacion independiente exhaustiva y una clarificacion explicita de la licencia por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovered
- Perfil del autor (Convergent Intelligence LLC: Research Division): https://huggingface.co/reaperdoesntknow
- Documento del marco DISC: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Three Teachers to Dual Cognition: https://huggingface.co/reaperdoesntknow/DualMind_Me
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
