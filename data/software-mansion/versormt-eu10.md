# software-mansion/versorMT-EU10

## Resumen

versorMT-EU10 es un modelo de traducción automática multilingüe desarrollado por software-mansion (Software Mansion Labs) que traduce directamente entre cualquiera de 10 lenguas europeas: alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués y rumano. Cubre las 90 direcciones posibles sin pasar por el inglés como pivote, algo poco habitual en modelos de su tamaño. Con solo 45 millones de parámetros, el modelo está disenado para ejecutarse en dispositivo (on-device), lo que lo hace relevante para aplicaciones de traducción local sin conexión ni dependencia de servidores.

La innovación principal es el uso de rotaciones ortogonales (versores) para alinear los espacios de embeddings entre lenguas. Cada idioma dispone de dos matrices ortogonales: una que rota los embeddings de entrada antes del codificador y otra que rota la salida del codificador para fijar el idioma de destino. Así, dos matrices por lengua cubren las 90 direcciones sin necesidad de etiquetas de idioma. El resto es un transformer encoder-decoder de anchura 512, con 5 capas de codificador ejecutadas dos veces y 3 capas de decodificador con mezcla de expertos.

El modelo se entrena sobre unos 20 millones de ejemplos (el mismo número por dirección) extraídos de Wikipedia, HPLT 3.0, Europarl v8 y Tatoeba, con traducciones generadas por un profesor de 9B parámetros (Index-Translate 9B). Alcanza 52,9 chrF en FLORES-200, prácticamente a la par de NLLB-200 destilado de 600M (53,1 chrF) siendo 14 veces más pequeno y 15 veces más rápido en CPU. Se distribuye en formatos ExecuTorch para CPU (XNNPACK) y GPU de Apple (MLX), además de pesos para navegador (ruNNtime).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con rotaciones ortogonales por idioma; 5 capas de encoder ejecutadas dos veces, 3 capas de decoder con mezcla de expertos; anchura 512 |
| Parametros totales | 45M |
| Parametros activos | no disponible (mezcla de expertos en el decoder, sin desglose publicado) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (se menciona fp32 en PyTorch para benchmarks; formatos ExecuTorch y pesos para navegador) |
| Idiomas soportados | de, el, en, es, fr, it, nl, pl, pt, ro (90 direcciones) |
| Licencia | software-mansion-ai-license (other) |
| Formato de pesos | safetensors; ExecuTorch (XNNPACK para CPU, MLX para GPU Apple); pesos para navegador (ruNNtime) |

## Arquitectura y entrenamiento

La arquitectura se basa en la idea de que traducir es más sencillo si la entrada ya se parece a una traducción palabra por palabra al idioma de destino: la red solo tiene que corregir orden de palabras, gramática e idiomatismos. Para lograrlo, todas las lenguas comparten una única tabla de embeddings de tokens y cada frase se rota dos veces. Primero, antes del codificador, cada idioma tiene una matriz ortogonal y las matrices del idioma origen y destino juntas rotan cada embedding de origen; estas matrices se ajustan antes del entrenamiento para que inicialmente la rotación acerque una palabra a su traducción. Después, tras el codificador, una segunda matriz ortogonal por idioma (la del idioma destino) rota la salida del codificador y fija la lengua en la que escribe el decodificador. El codificador tiene anchura 512 con 5 capas ejecutadas dos veces, y el decodificador tiene 3 capas con mezcla de expertos.

El entrenamiento usa aproximadamente 20 millones de ejemplos, el mismo número para cada una de las 90 direcciones. Cada ejemplo es un pasaje real de 1 a 64 frases consecutivas de un mismo documento (unas 1,6 frases de media, hasta 1.600 caracteres) extraído de Wikipedia (wikimedia/wikipedia, 20231101), texto web de HPLT 3.0 y Europarl v8, más frases sueltas de Tatoeba. Los objetivos son traducciones del pasaje completo generadas por Index-Translate 9B. Tras el entrenamiento se aplican tres rondas de fine-tuning sobre ejemplos nuevos orientados a los errores persistentes del modelo, y finalmente se promedian esos pesos con los anteriores. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Traducción directa entre las 90 combinaciones de los 10 idiomas soportados, sin pivote por inglés.
- Traducción de frases sueltas y de pasajes completos de hasta 512 tokens en una sola pasada.
- Sin necesidad de etiquetas de idioma en la entrada: las matrices de rotación determinan origen y destino.
- Generación con beam search (beam 4 en los benchmarks) y prohibición de repetición de 3-gramas por defecto.
- Ejecución en dispositivo: programas ExecuTorch para CPU (XNNPACK) y GPU de Apple (MLX), y pesos para navegador (ruNNtime).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a los 10 idiomas europeos listados; no se documentan otros idiomas.

## Casos de uso

- Traducción local en aplicaciones de escritorio y móvil: el modelo cabe en 1,9 GB de repo y corre en CPU de portátil a 128 ms por frase, lo que permite integrar traducción sin conexión en editores, clientes de correo o apps de notas sin enviar texto a un servidor.
- Traducción en el navegador: los pesos para ruNNtime permiten traducir contenido directamente en el cliente, útil para extensiones o webs que necesitan traducir texto de usuario preservando la privacidad.
- Traducción de documentación técnica y artículos: al aceptar pasajes de hasta 512 tokens y mantener coherencia entre frases consecutivas de un mismo documento, es adecuado para traducir secciones completas de manuales o páginas wiki entre lenguas europeas.
- Atención al cliente multilingüe en el borde: integrado en un dispositivo o en un servidor ligero, puede traducir mensajes de soporte entre, por ejemplo, polaco y español en tiempo real, con latencia de milisegundos y sin coste por token de API.
- Subtitulado y transcripción: la baja latencia (128 ms por frase en CPU) permite traducir subtítulos o transcripciones en directo entre pares de lenguas europeas dentro de un pipeline local.
- Preprocesado en pipelines de datos: puede usarse para normalizar o traducir corpus multilingües (por ejemplo, alinear datos de HPLT o Wikipedia) antes de alimentar modelos mayores, gracias a su bajo coste computacional.
- Herramientas de accesibilidad: traducción instantánea en lectores de pantalla o sistemas de comunicación aumentativa, donde el modelo se ejecuta en el propio dispositivo del usuario.

## Benchmarks y rendimiento

FLORES-200 devtest, las 1.012 frases de las 90 direcciones, frente a otros modelos únicos que las cubren todas; medias sobre las direcciones. Todos con beam 4; versorMT además prohíbe 3-gramas repetidos. Tiempo de CPU: media por frase sobre una frase FLORES por dirección, de una en una, en el mismo portátil Apple M-series; versorMT en fp32 PyTorch sin cuantizar.

| Modelo | Parametros | chrF ↑ | chrF++ ↑ | BLEU ↑ | spBLEU ↑ | COMET-22 ↑ | MetricX-24 ↓ | Tiempo CPU ↓ |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| **versorMT-EU10** | **45M** | 52,9 | 50,1 | 23,0 | 29,3 | 83,8 | 3,30 | **128 ms** |
| NLLB-200 distilled 600M | 615M | 53,1 | 50,4 | 24,7 | 30,5 | 84,9 | 3,06 | 1.954 ms |
| SMaLL-100 | 333M | 51,8 | 49,1 | 22,6 | 28,2 | 82,2 | 3,99 | 778 ms |
| M2M-100 418M | 484M | 51,0 | 48,3 | 21,8 | 27,2 | 81,5 | 4,18 | 1.526 ms |
| OPUS-MT mul-mul | 250M | 49,8 | 47,1 | 20,3 | 25,4 | 79,0 | 5,16 | 793 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 45M de parámetros, los pesos en fp32 ocupan aproximadamente 180 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (XNNPACK) y GPU de Apple (MLX). Cualquier GPU moderna puede ejecutarlo, pero no hay datos de rendimiento en GPU dedicada.
- Cabe en GPU consumer: sí, con amplio margen, dado su tamano de 45M de parámetros.
- Opciones de despliegue: ExecuTorch (XNNPACK para CPU, MLX para GPU Apple), pesos para navegador con ruNNtime, y PyTorch (fp32) para benchmarks.
- Latencia y throughput: 128 ms por frase en CPU de portátil Apple M-series (fp32, sin cuantizar, una frase a la vez); no se publican datos de throughput por lotes ni de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF (FLORES-200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| versorMT-EU10 | 45M | 512 tokens | 52,9 | software-mansion-ai-license | Hugging Face, GitHub, demo |
| NLLB-200 distilled 600M | 615M | no disponible en la informacion | 53,1 | CC-BY-NC 4.0 (no confirmado en la informacion) | Hugging Face |
| SMaLL-100 | 333M | no disponible en la informacion | 51,8 | no disponible en la informacion | Hugging Face |
| M2M-100 418M | 484M | no disponible en la informacion | 51,0 | no disponible en la informacion | Hugging Face |
| OPUS-MT mul-mul | 250M | no disponible en la informacion | 49,8 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Cobertura lingüística restringida a 10 lenguas europeas; no traduce a ni desde otros idiomas.
- Ventana de contexto de 512 tokens: los documentos más largos deben dividirse en fragmentos.
- Riesgo de alucinación y de errores en terminología especializada, propio de modelos de traducción neuronales pequenos; no se documentan evaluaciones específicas de sesgo.
- Los benchmarks se han medido en fp32 sin cuantizar y en una única máquina; el rendimiento puede variar en otros entornos.
- La licencia software-mansion-ai-license (v1.0) es distinta de las licencias open source estándar; es necesario revisar sus términos antes de un uso comercial.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe usarse como modelo de propósito general.
- El entrenamiento se basa en traducciones generadas por un profesor de 9B parámetros, lo que puede propagar sus errores y sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/versorMT-EU10
- GitHub: https://github.com/software-mansion-labs/versorMT-EU10
- Demo (Space): https://huggingface.co/spaces/software-mansion/versorMT-EU10-runntime
- Licencia: https://ai.swmansion.com/license/v1.0
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- SMaLL-100: https://huggingface.co/alirezamsh/small100
- M2M-100 418M: https://huggingface.co/facebook/m2m100_418M
- OPUS-MT mul-mul: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-mul
