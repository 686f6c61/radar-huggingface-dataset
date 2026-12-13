# semfence/tiny-voca-ptbr

## Resumen

tiny-voca-ptbr es un modelo de síntesis de voz (text-to-speech) en portugués de Brasil desarrollado por SemFence, con el investigador Gustavo Toledo al frente. Se trata de una adaptación de la receta del modelo tiny-voca de Muhammed Nazeem al portugués brasileño, entrenada desde cero sin pesos preentrenados. Con solo 4.533.259 parámetros en el modelo completo (incluido el generador de onda), está diseñado para inferencia en entornos con recursos muy limitados: CPU, GPU de Mac vía Metal/MPS y navegador mediante WebGPU o WASM.

El modelo ofrece dos voces sintéticas, `F_s4` (femenina) y `M_sm4` (masculina), y produce audio mono a 24 kHz. La entrada es texto que se convierte en fonemas mediante el fonemizador dizione-ptbr, que trabaja con un alfabeto de 55 símbolos. Su relevancia radica en demostrar que es posible obtener TTS inteligible en una lengua concreta con un presupuesto de parámetros ínfimo y con despliegue íntegro en el cliente, sin que el texto salga del dispositivo del usuario.

El modelo se distribuye en formato PyTorch (float32) y ONNX (opset 17), lo que facilita su integración en aplicaciones web y de escritorio. Está limitado exclusivamente al portugués de Brasil: el autor advierte explícitamente que no sirve para portugués de Portugal ni para otras lenguas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS entrenado desde cero; incluye generador de onda) |
| Parámetros totales | 4.533.259 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en float32) |
| Idiomas soportados | portugués de Brasil (pt-BR) únicamente |
| Licencia | CC BY 4.0 (pesos; crédito obligatorio a SemFence y Gustavo Toledo). Código: Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, float32) y ONNX (`model.onnx`, float32, opset 17) |

Otros datos técnicos: salida de audio a 24 kHz mono; entrada de texto convertida a fonemas mediante dizione-ptbr (55 símbolos); checkpoint PyTorch de 18,2 MB (paso 104.000) y exportación ONNX de 21,4 MB; tamaño total del repositorio de 0,1 GB.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de que se trata de un sistema TTS completo con generador de onda y de que sigue la receta de tiny-voca. El modelo se entrenó desde cero, sin inicialización a partir de pesos preentrenados, lo que constituye una decisión deliberada para mantener el tamaño en torno a los 4,5 millones de parámetros.

El entrenamiento se realizó con 24,7 horas de habla sintética, según los datasets referenciados `semfence/ptbr-synthetic-speech` y `semfence/ptbr-sentences`. No se especifica en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La innovación principal del proyecto es la receta de bajo coste aplicada a una lengua concreta, junto con un fonemizador propio (dizione-ptbr) con implementaciones en Python y TypeScript de salida idéntica, lo que permite coherencia entre el entrenamiento y el despliegue en navegador.

## Capacidades

- Síntesis de voz a partir de texto en portugués de Brasil, con salida mono a 24 kHz.
- Dos voces sintéticas seleccionables: `F_s4` (femenina) y `M_sm4` (masculina).
- Control de velocidad de habla mediante el parámetro `--speed` (valor por defecto 1,0).
- Control de tono: `--pitch-shift` (desplazamiento en el log de F0; 0,058 equivale aproximadamente a un semitono) y `--pitch-range` (variación de tono en torno a la media).
- Entrada de texto directa o desde fichero (`--text-file`).
- Conversión de texto a fonemas mediante dizione-ptbr, con manejo de números, fechas, horas y cantidades monetarias (según los ejemplos de la model card: "15h30", "14/03/2026", "R$ 1.250,50").
- Inferencia en CPU, GPU de Mac (Metal/MPS) y navegador (WebGPU o WASM).
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura por voz en aplicaciones web sin servidor: el modelo se ejecuta íntegramente en el navegador mediante WebGPU o WASM, de modo que el texto del usuario nunca abandona su dispositivo. Adecuado para lectores de artículos, accesibilidad y asistencia a personas con discapacidad visual.
- Asistentes de voz para portugués de Brasil en el edge: con 4,5 millones de parámetros y un checkpoint de 18,2 MB, puede empaquetarse en aplicaciones móviles o de escritorio para respuestas habladas sin conexión ni coste de API.
- Generación de avisos y notificaciones habladas: anuncios de reuniones, vencimientos de pago o recordatorios con fechas y cifras, aprovechando el manejo de números y formatos brasileños que muestra la model card.
- Prototipado rápido de interfaces de voz: al ser un modelo pequeño con licencia permisiva y código Apache-2.0, sirve para validar flujos de conversación y experiencia de usuario antes de invertir en un TTS comercial de mayor calidad.
- Contenido educativo y de aprendizaje de idiomas: lectura de frases y textos en pt-BR con dos voces y control de velocidad, útil para ejercicios de comprensión auditiva o para practicar pronunciación.
- Síntesis de voz para pruebas automatizadas: generación de audio de referencia en pipelines de test de sistemas de reconocimiento de voz o de aplicaciones de audio, con coste computacional mínimo.
- Narración de textos largos por lotes: al ejecutarse en CPU y con un consumo de recursos muy bajo, permite procesar grandes volúmenes de texto a audio en servidores modestos, aceptando la calidad limitada propia de un modelo de este tamaño.

## Benchmarks y rendimiento

El repositorio incluye un informe de evaluación completo en `eval/report.json` con WER por clip y transcripciones, pero los valores numéricos no se recogen en la información proporcionada. No se han publicado resultados de benchmarks (WER, MOS u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,5 millones de parámetros en float32, el peso de los tensores ronda los 18 MB, por lo que la huella de memoria es mínima y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; el autor documenta soporte para la GPU de Mac vía Metal/MPS. No se especifican modelos concretos como A100, H100 o RTX 4090 porque el modelo no los necesita.
- GPU de consumo: sí, cabe en cualquier GPU de consumo e incluso en CPU. El despliegue en navegador requiere WebGPU o, en su defecto, WASM.
- Opciones de despliegue: PyTorch (script `tiny_voca.infer` del repositorio), ONNX Runtime y ejecución en navegador vía WebGPU/WASM. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Despliegue en navegador |
|---|---|---|---|---|---|
| tiny-voca-ptbr | 4.533.259 | pt-BR | PyTorch, ONNX | CC BY 4.0 (pesos) / Apache-2.0 (código) | Sí (WebGPU/WASM) |
| tiny-voca (n4ze3m) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Alternativas TTS multilingües de gran tamaño | no disponible en la información | múltiples | no disponible | varía | habitualmente no |

La información proporcionada solo permite comparar con tiny-voca, del que se sabe que es la receta original en la que se basa este modelo, pero sin datos de parámetros, licencia ni rendimiento. Para el resto de alternativas TTS de la misma categoría no se dispone de datos en la información consultada.

## Limitaciones y advertencias

- Solo funciona en portugués de Brasil; el autor advierte explícitamente que no sirve para portugués de Portugal ni para otras lenguas.
- Solo dispone de dos voces sintéticas (`F_s4` y `M_sm4`); no hay clonación de voz ni voces adicionales.
- La calidad de audio es la esperable de un modelo de 4,5 millones de parámetros entrenado con 24,7 horas de habla sintética; puede presentar artefactos, prosodia limitada y errores en palabras poco frecuentes o nombres propios.
- Al entrenarse con habla sintética, puede heredar los sesgos y limitaciones acústicas del generador utilizado para crear el corpus.
- Riesgo de errores de pronunciación en siglas, extranjerismos y números con formatos no contemplados por el fonemizador dizione-ptbr.
- La licencia CC BY 4.0 de los pesos exige atribución a SemFence y Gustavo Toledo; es compatible con uso comercial siempre que se mantenga el crédito indicado en el fichero NOTICE.
- El modelo está pensado para inferencia en el cliente; no se documentan optimizaciones para servidores de alta concurrencia ni métricas de latencia o throughput.
- No se han publicado datos de benchmarks en la información disponible, por lo que la evaluación de calidad debe hacerse con el informe `eval/report.json` del propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semfence/tiny-voca-ptbr
- Demo en navegador (Space): https://huggingface.co/spaces/semfence/tiny-voca-ptbr-demo
- Código: https://github.com/SemFence/tiny-voca-ptbr
- Fonemizador en Python: https://github.com/SemFence/dizione-ptbr
- Fonemizador en TypeScript: https://github.com/SemFence/dizione-ptbr-js
- Dataset de habla sintética: https://huggingface.co/datasets/semfence/ptbr-synthetic-speech
- Dataset de frases: https://huggingface.co/datasets/semfence/ptbr-sentences
- Modelo original tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
