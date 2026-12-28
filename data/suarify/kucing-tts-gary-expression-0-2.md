# Suarify/kucing-tts-gary-expression-0.2

## Resumen

Kucing TTS: Gary Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en malayo (`ms`) desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de una variante del modelo Kucing TTS centrada en la voz "Gary", a la que se anaden etiquetas de expresion en malayo que modifican tono, volumen y velocidad de habla antes del vocoder, ademas de etiquetas de evento que insertan clips cortos con la voz de Gary.

El modelo se distribuye exclusivamente como grafo ONNX cuantizado de 8.462.021 bytes (8,46 MB), lo que lo hace muy ligero y apto para inferencia en navegador o en entornos con recursos limitados. La version 0.2 introduce un grafo seguro para WebGPU, manteniendo los pesos sin cambios respecto a la version 0.1.

Su relevancia es acotada: cubre un nicho concreto (TTS en malayo con marcas de expresion) y no publica metricas objetivas (CER ni puntuaciones de escucha) para las variantes de expresion, por lo que su evaluacion en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz (detalles de arquitectura no disponibles); pipeline `style_text_to_speech_2` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`, ~8,46 MB) |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se especifica es el mecanismo de control expresivo: las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`) aplican multiplicadores fijos sobre tono, volumen y velocidad de habla antes de pasar por el vocoder, por lo que no representan emociones "actuadas" sino modificaciones acusticas deterministas.

Las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos sintetizados con la voz de Gary. En la version 0.2 el cambio respecto a 0.1 es exclusivamente el grafo seguro para WebGPU, sin modificaciones en los pesos.

## Capacidades

- Sintesis de voz en malayo a partir de texto.
- Control expresivo mediante etiquetas de estilo en malayo que ajustan tono, volumen y velocidad.
- Insercion de eventos vocales cortos con la voz del personaje (risa, suspiro, llanto, jadeo).
- Ejecucion mediante ONNX Runtime, con grafo compatible con WebGPU en la version 0.2.
- Uso programatico sencillo a traves de la libreria `kucing` (`Kucing('onnx/model_quantized.onnx')`).
- No dispone de soporte de tool calling, agentes, vision ni otras modalidades.

## Casos de uso

- Aplicaciones web en navegador: el grafo ONNX de 8,46 MB y el soporte WebGPU permiten integrar TTS en el cliente sin servidor de inferencia, con latencia baja y sin enviar texto a terceros.
- Prototipado de asistentes de voz en malayo: la API de una linea de la libreria `kucing` facilita generar audio en pruebas de concepto y demos.
- Creadores de contenido en malayo: generacion de locuciones con variaciones de estilo para videos cortos, audiolibros amateur o contenido en redes.
- Sistemas de avisos y notificaciones: frases pregrabadas o dinamicas con marcas de estilo para distinguir alertas graves (`[marah]`, `[takut]`) de mensajes neutros (`[tenang]`).
- Videojuegos y personajes virtuales: el personaje "Gary" con eventos vocales (`[ketawa]`, `[hela]`) sirve para dialogos breves de NPC con carga emotiva ligera.
- Educacion de idiomas: reproduccion de frases de ejemplo en malayo con entonacion variada para practicar comprension auditiva.
- Accesibilidad en dispositivos con recursos limitados: al ser un modelo de menos de 10 MB, puede ejecutarse en moviles o entornos embebidos donde no cabe un TTS de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay CER ni puntuacion de escucha publicada para las variantes de expresion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que la huella de memoria es minima (del orden de decenas de MB incluyendo el runtime).
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores modernos) o cualquier GPU compatible con ONNX Runtime; no se especifican modelos concretos.
- Cabe en GPU de consumo y en CPU: si, con margen amplio, e incluso en moviles y entornos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), WebGPU en navegador, y la libreria `kucing` como envoltorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, un TTS multilingue como XTTS-v2 o un TTS de tamano pequeno tipo Piper cubririan necesidades similares, pero no hay cifras en la informacion disponible para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kucing TTS: Gary Expression 0.2 | no disponible (ONNX de 8,46 MB) | no aplica | Malayo | Apache-2.0 | ONNX | Etiquetas de estilo y evento |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- No hay metricas objetivas publicadas (CER, MOS o puntuaciones de escucha) para las variantes de expresion, por lo que la calidad percibida debe validarse por cuenta propia.
- Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad: no son emociones modeladas de forma realista y pueden sonar artificiales en frases largas o complejas.
- Cobertura linguistica limitada al malayo (`ms`); no hay soporte declarado de otros idiomas.
- Es un modelo de sintesis de voz pequeno, con las limitaciones tipicas de prosodia y naturalidad de modelos de este tamano.
- Riesgo de alucinacion o artefactos acusticos: no documentado, pero no se ofrecen garantias de calidad.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; la model card anade un descargo explicito de responsabilidad ("AS IS", sin garantia ni cobertura de responsabilidad por parte de Suarify).
- La model card solicita indicar que la voz es sintetica cuando se utilice.
- No se especifican requisitos de atribucion adicionales ni restricciones de uso mas alla de la licencia y el descargo.
- Modelo independiente de Suarify; no se declara relacion con otros proyectos "kucing-tts".

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-expression-0.2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
