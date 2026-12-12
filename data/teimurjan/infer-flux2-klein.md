# teimurjan/infer-flux2-klein

## Resumen

infer-flux2-klein es un paquete de pesos derivado de FLUX.2 [klein] 4B, el modelo de generacion de imagenes de Black Forest Labs, reempaquetado por el desarrollador independiente teimurjan para ejecutarse integramente en el navegador Safari de un iPhone mediante WebGPU. No se trata de un modelo entrenado desde cero ni de un lanzamiento oficial: es una compilacion de artefactos cuantizados y destilados que suman 1,28 GB y emplean el formato de fichero plano propio de la herramienta "infer", ilegible por otros programas sin modificaciones.

El paquete combina tres piezas: la red de imagenes de bonsai-image-ternary-4B (FLUX.2 klein 4B con pesos ternarios -1, 0 y 1, empaquetados cinco por byte), un lector de texto reducido construido a partir de las 21 primeras capas de Qwen3-0.6B y destilado durante una hora para imitar las salidas de Qwen3-4B (el codificador de texto original de klein), y el decodificador VAE de FLUX.2 klein en float16. El resultado es un pipeline text-to-image de muy bajo coste computacional, pensado para demostrar que la generacion de imagenes con difusion puede caber en un telefono.

Su relevancia es fundamentalmente experimental: documenta una via de compresion agresiva (ternarizacion de la red de imagenes, sustitucion del text encoder por uno 6,7 veces menor) y su coste en calidad. Las limitaciones son severas y declaradas por el autor: 256 x 256 pixeles, 4 pasos de muestreo y un maximo de 64 tokens de prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (red de imagenes tipo FLUX.2 klein) con text encoder transformer (Qwen3-0.6B truncado) y VAE decoder |
| Parametros totales | no disponible (la red de imagenes deriva de FLUX.2 klein 4B; el lector de texto usa las 21 primeras capas de Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | maximo 64 tokens de prompt |
| Tipos de cuantizacion | Pesos ternarios (-1, 0, 1) empaquetados 5 por byte en la red de imagenes; matrices grandes fuera de bloques redondeadas a 4 bits; lector de texto a 4 bits; VAE en float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato plano propio de la herramienta infer (no compatible con otros programas sin modificaciones); tamano total 1,28 GB |

## Arquitectura y entrenamiento

La red de imagenes procede de prism-ml/bonsai-image-ternary-4B-mlx-2bit, que es FLUX.2 [klein] 4B con los pesos ternarizados a los valores -1, 0 y 1. Sobre esa base, teimurjan aplica tres cambios: empaqueta cinco pesos por byte, redondea a 4 bits las matrices grandes situadas fuera de los bloques y elimina la primera matriz del texto (context_embedder), ya que el lector de texto la incorpora. El VAE se reduce a su mitad decodificadora en float16, y el tokenizador se conserva sin cambios respecto al commit original de FLUX.2 klein.

El componente mas interesante es el lector de texto: en lugar del codificador Qwen3-4B de klein, se emplean las 21 primeras capas de Qwen3-0.6B mas una matriz, partiendo del text encoder de radames/flux2-klein-edge-web. Este lector se entreno durante una hora para reproducir los valores de Qwen3-4B, usando captions de Conceptual Captions, prompts de DiffusionDB y peticiones inventadas; nunca vio imagenes. Despues se redondeo a 4 bits. Se trata, por tanto, de una destilacion de representaciones textuales, no de un entrenamiento multimodal.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion fija de 256 x 256 pixeles.
- Muestreo en 4 pasos, lo que reduce drasticamente el coste de inferencia frente a los 20-50 pasos habituales en modelos de difusion.
- Procesamiento de prompts de hasta 64 tokens.
- Ejecucion en el navegador Safari de iPhone mediante WebGPU, sin servidor.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades multimodales mas alla de la generacion de imagen.
- Capacidades multilingues: no disponibles (el lector de texto se entreno con datos en ingles: Conceptual Captions y DiffusionDB).

## Casos de uso

- Demostracion de generacion de imagenes en dispositivo: el paquete permite mostrar en una pagina web como un iPhone ejecuta un modelo de difusion completo en local, sin enviar prompts a ningun servidor, lo que resulta adecuado para articulos tecnicos y charlas sobre inferencia en el borde.
- Prototipado de interfaces creativas offline: una aplicacion web progresiva puede ofrecer generacion de miniaturas o avatares de 256 x 256 sin conexion, aprovechando el tamano reducido del paquete (1,28 GB) y la ausencia de coste de servidor.
- Investigacion sobre cuantizacion ternaria: sirve como caso de estudio reproducible del impacto de pesos ternarios y de la sustitucion de un text encoder grande por uno pequeno destilado, comparando resultados frente a FLUX.2 klein original.
- Pruebas de concepto de privacidad: escenarios donde el prompt no debe salir del dispositivo (contenido sensible, entornos sanitarios o educativos) pueden beneficiarse de la ejecucion local, aceptando la baja resolucion.
- Generacion de placeholders y bocetos rapidos: en pipelines de diseno, el modelo puede producir imagenes de baja fidelidad en 4 pasos para iterar conceptos antes de recurrir a un modelo mayor en servidor.
- Educacion en compresion de modelos: el desglose de sus cuatro artefactos (image_ternary, reader_q4, vae_f16, tokenizer) lo convierte en material didactico para explicar empaquetado de pesos, destilacion y recorte de componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en terminos de GPU de escritorio; el paquete esta disenado para ejecutarse en memoria unificada de un iPhone mediante WebGPU.
- GPU recomendadas: no aplica en el escenario objetivo (Safari en iPhone con WebGPU). No se documentan GPU de escritorio compatibles.
- Cabe en GPU de consumo: no confirmado; el formato de fichero plano de infer no es legible por llama.cpp, vLLM ni Ollama sin modificaciones.
- Opciones de despliegue: exclusivamente la herramienta infer en Safari con WebGPU, segun la model card. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Se conocen los parametros de muestreo (4 pasos, 256 x 256, maximo 64 tokens), pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de prompt | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infer-flux2-klein | Red de imagenes derivada de 4B (ternaria); lector de texto de 0,6B truncado | 64 tokens | 256 x 256, 4 pasos | Apache 2.0 | Hugging Face, formato plano de infer |
| black-forest-labs/FLUX.2-klein-4B | 4B (red de imagenes) + Qwen3-4B (text encoder) | no disponible | no disponible | no disponible | Hugging Face |
| prism-ml/bonsai-image-ternary-4B-mlx-2bit | 4B ternario | no disponible | no disponible | no disponible | Hugging Face |
| radames/flux2-klein-edge-web | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los datos de las alternativas no estan detallados en la informacion proporcionada; solo se dispone de sus identificadores y de la relacion de derivacion respecto a este paquete.

## Limitaciones y advertencias

- Resolucion fija de 256 x 256 pixeles, insuficiente para la mayoria de usos profesionales de imagen.
- Solo 4 pasos de muestreo, lo que limita el detalle fino.
- Maximo de 64 tokens por prompt; peticiones largas o complejas se truncan.
- El lector de texto reducido pierde detalles que el original conserva, especialmente cuando el prompt enumera o situa varios objetos.
- Los pesos ternarios degradan la fidelidad, sobre todo en escenas con conteo o colocacion de multiples elementos.
- El lector de texto se entreno solo con datos en ingles (Conceptual Captions, DiffusionDB) y nunca vio imagenes; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion visual: al ser un modelo generativo de imagenes, puede producir contenido incoherente o no solicitado; no se documentan filtros de seguridad.
- No es un lanzamiento oficial de Black Forest Labs, Prism ML ni el equipo de Qwen; el autor lo declara explicitamente.
- El formato de fichero plano de infer impide su uso directo en otros frameworks sin modificaciones.
- Aunque la licencia es Apache 2.0, deben respetarse los avisos (LICENSE, NOTICE) de cada fuente original.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que implica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teimurjan/infer-flux2-klein
- Modelo base de la red de imagenes: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-mlx-2bit (commit 2c24c81b934a658ba5590cf39088ba929985b4a8)
- Modelo base del VAE y tokenizador: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B (commit e7b7dc27f91deacad38e78976d1f2b499d76a294)
- Origen del text encoder: https://huggingface.co/radames/flux2-klein-edge-web (commit e8f306c29bae4ea18a4d81a3d79507d91e05e94f)
- Modelo base del lector de texto: https://huggingface.co/Qwen/Qwen3-0.6B
