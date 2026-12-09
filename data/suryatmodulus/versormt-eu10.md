# suryatmodulus/versorMT-EU10

## Resumen

versorMT-EU10 es un modelo de traducción automática multilingüe desarrollado por suryatmodulus (software-mansion-labs) que traduce directamente entre cualquier par de 10 lenguas europeas (alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués y rumano), cubriendo las 90 direcciones posibles sin pasar por el inglés como pivote. Con solo 45 millones de parámetros, alcanza 52,9 chrF en FLORES-200, prácticamente a la par del NLLB-200 distilled 600M (53,1 chrF), que es 14 veces más grande.

La innovación central es el uso de rotaciones ortogonales ("versores"): cada lengua dispone de dos matrices ortogonales que rotan los embeddings de entrada antes del codificador y la salida del codificador antes del decodificador, de modo que dos matrices por lengua cubren las 90 direcciones sin necesidad de etiquetas de idioma. El modelo está pensado para inferencia en dispositivo (on-device), con formatos ExecuTorch para CPU (XNNPACK) y GPU de Apple (MLX), además de pesos para navegador.

Su relevancia actual radica en la eficiencia: 128 ms por frase en la CPU de un portátil, unas 15 veces más rápido que NLLB-200 600M, con una calidad casi idéntica. Esto lo hace adecuado para traducción local, privada y de baja latencia en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder, anchura 512; 5 capas de encoder ejecutadas dos veces y 3 capas de decoder con mezcla de expertos (MoE); rotaciones ortogonales por lengua |
| Parametros totales | 45M |
| Parametros activos | no disponible (MoE en el decoder, sin desglose publicado) |
| Longitud de contexto | hasta 512 tokens |
| Tipos de cuantizacion | no disponible (la model card menciona fp32 en PyTorch; formatos ExecuTorch para CPU/GPU) |
| Idiomas soportados | de, el, en, es, fr, it, nl, pl, pt, ro (10 lenguas, 90 direcciones) |
| Licencia | software-mansion-ai-license (other; enlace: https://ai.swmansion.com/license/v1.0) |
| Formato de pesos | safetensors, ExecuTorch (XNNPACK para CPU, MLX para GPU de Apple), pesos para navegador (ruNNtime) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de anchura 512, con 5 capas de encoder que se ejecutan dos veces y 3 capas de decoder que incorporan una mezcla de expertos. Todas las lenguas comparten una única tabla de embeddings de tokens. La innovación clave son las rotaciones: cada lengua tiene una matriz ortogonal que rota los embeddings de origen y destino juntos antes del encoder (ajustada previamente al entrenamiento para acercar cada palabra a su traducción), y una segunda matriz ortogonal que rota la salida del encoder para fijar la lengua de destino en el decoder. Así, dos matrices por lengua cubren las 90 direcciones sin etiquetas de idioma.

El entrenamiento usó aproximadamente 20 millones de ejemplos, el mismo número para cada una de las 90 direcciones. Cada ejemplo es un pasaje real de 1 a 64 frases consecutivas (media de 1,6 frases, hasta 1.600 caracteres) extraído de Wikipedia (wikimedia/wikipedia, 20231101), texto web HPLT 3.0 y Europarl v8, más frases sueltas de Tatoeba. Los objetivos son traducciones del pasaje completo generadas por un profesor Index-Translate 9B. Tras el entrenamiento se aplicaron tres rondas de fine-tuning sobre ejemplos nuevos orientados a los errores persistentes del modelo, y finalmente se promediaron esos pesos con los anteriores.

## Capacidades

- Traducción directa entre las 90 direcciones de los 10 idiomas, sin pivote por inglés.
- Traducción de frases sueltas o de pasajes completos de hasta 512 tokens de una vez.
- Multilingüismo nativo: 10 lenguas europeas cubiertas con una sola red.
- Inferencia en dispositivo: programas ExecuTorch para CPU (XNNPACK) y GPU de Apple (MLX), y pesos para navegador (ruNNtime).
- Decodificación con beam search (beam 4) y prohibición de repetición de 3-gramas por defecto.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Traducción local en el navegador: los pesos para ruNNtime permiten traducir texto sin enviar datos a un servidor, útil para aplicaciones web con requisitos de privacidad.
- Traducción en dispositivos móviles y de escritorio: los programas ExecuTorch para CPU y GPU de Apple permiten integrar traducción offline en apps nativas con latencia de ~128 ms por frase.
- Atención al cliente multilingüe: con 90 direcciones directas y contexto de 512 tokens, puede traducir conversaciones multi-turno entre clientes y agentes en cualquiera de los 10 idiomas.
- Localización de documentación técnica: traducción de pasajes completos (hasta 512 tokens) manteniendo coherencia entre frases consecutivas, adecuada para manuales y guías.
- Subtitulado y transcripción: la baja latencia en CPU permite traducir frases de subtítulos en tiempo casi real en portátiles sin GPU.
- Procesamiento por lotes de bajo coste: al ser 15 veces más rápido que NLLB-200 600M en CPU, reduce el coste computacional de traducir grandes corpus europeos.
- Traducción de contenido web generado por usuarios: cubre las 10 lenguas más habituales en foros y plataformas europeas con un único modelo pequeño.

## Benchmarks y rendimiento

FLORES-200 devtest, las 1.012 frases de las 90 direcciones, medias sobre las direcciones. Beam 4 en todos los modelos; versorMT además prohíbe la repetición de 3-gramas. Tiempo de CPU: media por frase, una a una, en un portátil Apple M-series; versorMT en fp32 PyTorch sin cuantizar.

| Modelo | Parametros | chrF ↑ | chrF++ ↑ | BLEU ↑ | spBLEU ↑ | COMET-22 ↑ | MetricX-24 ↓ | Tiempo CPU ↓ |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| **versorMT-EU10** | **45M** | 52,9 | 50,1 | 23,0 | 29,3 | 83,8 | 3,30 | **128 ms** |
| NLLB-200 distilled 600M | 615M | 53,1 | 50,4 | 24,7 | 30,5 | 84,9 | 3,06 | 1.954 ms |
| SMaLL-100 | 333M | 51,8 | 49,1 | 22,6 | 28,2 | 82,2 | 3,99 | 778 ms |
| M2M-100 418M | 484M | 51,0 | 48,3 | 21,8 | 27,2 | 81,5 | 4,18 | 1.526 ms |
| OPUS-MT mul-mul | 250M | 49,8 | 47,1 | 20,3 | 25,4 | 79,0 | 5,16 | 793 ms |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 45M de parámetros, en fp32 ocupa aproximadamente 180 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; los formatos ExecuTorch están orientados a CPU (XNNPACK) y GPU de Apple (MLX). Para GPU NVIDIA no se documentan formatos específicos.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: ExecuTorch (XNNPACK para CPU, MLX para GPU de Apple), ruNNtime para navegador, y PyTorch en fp32 según los benchmarks.
- Latencia y throughput: 128 ms por frase en CPU de portátil Apple M-series (fp32, beam 4), unas 15 veces más rápido que NLLB-200 600M (1.954 ms) en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Direcciones | chrF (FLORES-200) | Tiempo CPU/frase | Licencia | Disponibilidad |
|:---|---:|---:|---:|---:|:---|:---|
| versorMT-EU10 | 45M | 90 (10 lenguas) | 52,9 | 128 ms | software-mansion-ai-license | Hugging Face, ExecuTorch, navegador |
| NLLB-200 distilled 600M | 615M | 200 lenguas | 53,1 | 1.954 ms | CC-BY-NC 4.0 | Hugging Face |
| SMaLL-100 | 333M | 100 lenguas | 51,8 | 778 ms | MIT | Hugging Face |
| M2M-100 418M | 484M | 100 lenguas | 51,0 | 1.526 ms | MIT | Hugging Face |
| OPUS-MT mul-mul | 250M | multilingüe | 49,8 | 793 ms | CC-BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- Cobertura limitada a 10 lenguas europeas; no soporta otras lenguas fuera de de, el, en, es, fr, it, nl, pl, pt, ro.
- Ventana de contexto de 512 tokens: los documentos más largos deben dividirse en fragmentos.
- Riesgo de alucinación y de errores en frases idiomáticas o dominios especializados, habitual en modelos de traducción pequeños.
- Sesgos potenciales heredados de los corpus de entrenamiento (Wikipedia, HPLT 3.0, Europarl, Tatoeba) y del profesor Index-Translate 9B.
- La licencia software-mansion-ai-license es "other": es imprescindible revisar sus términos antes de uso comercial.
- El modelo no documenta soporte de tool calling, agentes ni modalidades distintas del texto.
- Los benchmarks se midieron en fp32 sin cuantizar; el rendimiento puede variar con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/versorMT-EU10
- GitHub: https://github.com/software-mansion-labs/versorMT-EU10
- Demo: https://huggingface.co/spaces/software-mansion/versorMT-EU10-runntime
- Licencia: https://ai.swmansion.com/license/v1.0
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- SMaLL-100: https://huggingface.co/alirezamsh/small100
- M2M-100 418M: https://huggingface.co/facebook/m2m100_418M
- OPUS-MT mul-mul: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-mul
