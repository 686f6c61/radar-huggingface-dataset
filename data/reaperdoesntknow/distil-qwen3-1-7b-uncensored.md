# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. El objetivo declarado es eliminar los comportamientos de rechazo impuestos por el alineamiento de seguridad del modelo original, preservando al mismo tiempo las capacidades de razonamiento y generacion de texto del Qwen3 base. El modelo se presenta como el primer eslabon de una cadena de destilacion que continua en Disctil-Qwen3-1.7B.

Arquitectonicamente es un transformer causal denso de la familia Qwen3 (Qwen3ForCausalLM) con 2.031.739.904 parametros totales segun los metadatos del Hub, 28 capas, tamano oculto de 2048 y atencion con GQA (16 cabezas de consulta y 8 de clave/valor). La longitud de contexto declarada es de 40.960 tokens y el vocabulario de 151.936 entradas. El repositorio ocupa 8,1 GB en formato safetensors.

Su relevancia es limitada pero concreta: se trata de un modelo pequeno (categoria 1.7B) pensado para despliegue en el borde (edge) y para investigacion sobre destilacion sin alineamiento. La model card incluye una justificacion matematica basada en un marco propio denominado Discrepancy Calculus (DISC), aunque no se aportan resultados de evaluacion que respalden las afirmaciones de preservacion de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso, GQA) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03B; 1,7B efectivos segun el autor) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en este repositorio (existe una variante GGUF separada del autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura declarados en la model card: hidden size 2048, 28 capas, 16 cabezas de consulta y 8 de clave/valor (GQA), dimension intermedia 6144, vocabulario 151.936.

## Arquitectura y entrenamiento

El modelo mantiene sin modificaciones la arquitectura y el tokenizador de Qwen3-1.7B. Segun la model card, el entrenamiento consistio en un ajuste fino supervisado (SFT) con TRL sobre datos de instruccion "uncensored", con el fin de desplazar la distribucion de respuestas del modelo fuera de los patrones de rechazo. No se mencionan cambios estructurales, ni etapas de RLHF o DPO, ni datos sobre el numero de tokens de entrenamiento, la composicion del dataset o el proceso de destilacion concreto (a pesar de las etiquetas "distillation" y "knowledge-distillation").

La model card introduce un marco teorico propio, Discrepancy Calculus (DISC), que descompone la distribucion del profesor en componentes suaves, de salto y de Cantor mediante la identidad fundamental de malla, y define un operador de discrepancia para cuantificar el desajuste estructural local. Se cita un documento de metodologia titulado "Structure Over Scale" (DOI 10.57967/hf/8165) y un articulo teorico "On the Formal Analysis of Discrepancy Calculus". No hay evidencia en la informacion disponible de que este marco se haya aplicado efectivamente a este checkpoint concreto, mas alla de la declaracion del autor.

## Capacidades

- Generacion de texto autoregresiva en el estilo de Qwen3-1.7B, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento y generacion de codigo heredados del Qwen3 base, segun la afirmacion del autor de "preservar las capacidades de razonamiento y generacion"; no se aportan mediciones.
- Respuestas sin filtros de rechazo ante consultas tecnicas, analiticas o de investigacion, que es el proposito declarado del ajuste.
- Soporte de conversaciones multi-turno mediante la plantilla de chat de Qwen3.
- Capacidades de tool calling, agentes o modo de razonamiento (etiquetas think): no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no las menciona.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como punto de comparacion controlado frente a Qwen3-1.7B para estudiar cuanto del comportamiento de rechazo depende del SFT de alineamiento y cuanto afecta a la utilidad en tareas legitimas.
- Analisis de contenido tecnico sensible: evaluacion de vulnerabilidades, analisis de malware o discusion de temas de seguridad en entornos de investigacion donde los filtros de rechazo del modelo base interrumpen la conversacion.
- Generacion de texto en el borde: con 2,03B parametros y contexto de 40.960 tokens, es viable en dispositivos con recursos limitados para tareas de resumen, redaccion y clasificacion, siempre que se asuma el riesgo de contenido no filtrado.
- Prototipado de pipelines de destilacion: al ser el eslabon inicial de una cadena declarada (DiStil -> Disctil), puede usarse como base para experimentos de refinamiento con datos propios.
- Evaluacion de robustez de filtros: util para medir la eficacia de las politicas de seguridad de Qwen3 frente a un ajuste SFT adversario, en laboratorios de red teaming.
- Experimentos academicos de discrepancia estructural: la model card propone el marco DISC; el checkpoint puede servir como material de partida para reproducir o contrastar ese analisis.
- Aplicaciones internas de bajo riesgo con datos propios: generacion de documentacion tecnica o borradores en entornos cerrados donde el operador asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones cuantitativas con Qwen3-1.7B original.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica entre 5 y 6 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,5-3 GB; en 4 bits (si se convierte a GGUF o AWQ), alrededor de 1,5-2 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en tarjetas de 6 GB con cuantizacion de 8 bits.
- GPU recomendadas para produccion: A100, H100 o L40S para lotes grandes; RTX 4090 para inferencia de baja latencia en un solo usuario.
- Opciones de despliegue: transformers (ejemplo en la model card), vLLM y TGI para servidores; llama.cpp y Ollama requieren convertir los pesos a GGUF, ya que este repositorio solo publica safetensors. El autor mantiene una variante GGUF separada para DistilQwen3-1.7B-uncensored.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | 2,03B | 40.960 | no disponible | Hub (554 descargas) | SFT sin alineamiento sobre Qwen3-1.7B |
| Qwen3-1.7B (original) | 1,7B | 32.768 | Apache 2.0 | Hub oficial | Modelo base con alineamiento de seguridad; benchmarks publicados |
| Disctil-Qwen3-1.7B | no disponible | no disponible | no disponible | Hub (286 descargas) | Refinamiento DISC del modelo analizado |
| DistilQwen3-1.7B-uncensored | no disponible | no disponible | no disponible | Hub (351 descargas) | Variante paralela del mismo autor |

La comparativa cuantitativa de rendimiento no esta disponible: el modelo analizado no publica benchmarks, por lo que no puede contrastarse numericamente con Qwen3-1.7B ni con las variantes del mismo autor.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de 1,7B sin datos de evaluacion publicados, la fiabilidad factica no esta verificada; el ajuste SFT puede degradar capacidades del base sin que el autor lo haya medido.
- Ausencia de filtros de seguridad: el proposito del modelo es eliminar los rechazos de alineamiento, lo que implica que puede generar contenido danino o inapropiado sin advertencia. No es apto para aplicaciones orientadas al publico sin una capa de moderacion externa.
- Licencia no disponible: no se especifica la licencia del checkpoint; usar Qwen3-1.7B como base sugiere herencia de Apache 2.0, pero esto no esta confirmado en la informacion proporcionada. No debe asumirse uso comercial libre sin verificarlo.
- Idiomas no declarados: no hay informacion sobre el rendimiento multilingue del checkpoint.
- Procedencia y trazabilidad: el autor publica 49 modelos en un portafolio con afirmaciones metodologicas propias (DISC) sin revision por pares en la informacion disponible; las afirmaciones de "preservacion de capacidades" y "transferencia de capacidad sin alineamiento" no estan respaldadas por evaluaciones.
- Contexto: los 40.960 tokens declarados corresponden a la configuracion de Qwen3-1.7B; el rendimiento real en ventanas largas tras el SFT no esta verificado.
- Fecha de creacion inusual (2026-03-28) y actualizacion posterior (2026-12-20) en los metadatos del Hub; conviene verificar la integridad del repositorio antes de desplegarlo.
- Produccion: sin benchmarks, sin licencia clara y con comportamiento intencionalmente sin filtros, el modelo no es recomendable para despliegues productivos sin evaluacion propia y controles adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base declarado: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Siguiente eslabon de la cadena: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Portafolio del autor: https://huggingface.co/reaperdoesntknow
