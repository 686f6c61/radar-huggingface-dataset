# zelusmeetai/Qwen3-1.7B-LiteRT-MT6993

## Resumen
Qwen3-1.7B-LiteRT-MT6993 es un artefacto de despliegue publicado por zelusmeetai que contiene el modelo Qwen3-1.7B de Alibaba Qwen compilado de forma anticipada (ahead-of-time) con LiteRT-LM para la NPU MediaTek MT6993. No es un modelo entrenado desde cero, sino un ajuste/compilación del modelo base Qwen/Qwen3-1.7B con licencia Apache-2.0, empaquetado como fichero `.litertlm` de 1,8 GB en total del repositorio.

Su proposito practico es ejecutar inferencia local en el acelerador NPU del SoC MediaTek MT6993, algo relevante para aplicaciones moviles que quieren evitar depender de la nube. La model card indica una longitud de contexto de 4096 tokens y que se construyo para la aplicacion Tui AI. Es relevante ahora porque muestra el patron de distribucion de modelos open source en formato ejecutable especifico de hardware (LiteRT-LM), frente a los formatos clasicos safetensors o GGUF.

Por su naturaleza, el artefacto tiene un alcance muy restringido: solo funciona en dispositivos MT6993 con el runtime LiteRT-LM de NPU, y no se publican pesos en formatos generalistas ni datos de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (base: Qwen/Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (segun el nombre y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (segun la model card) |
| Tipos de cuantizacion | no disponible; se distribuye como fichero `.litertlm` compilado para NPU |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, `Qwen3-1.7B_MediaTek_MT6993.litertlm`) |

## Arquitectura y entrenamiento
No se proporcionan detalles de arquitectura en la informacion disponible. El artefacto deriva del modelo base Qwen/Qwen3-1.7B mediante compilacion ahead-of-time con LiteRT-LM para la NPU MediaTek MT6993, con una ventana de contexto configurada de 4096 tokens. No se documentan datos de entrenamiento, composicion del dataset, ni procesos de RLHF o DPO en esta ficha.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: el fichero `.litertlm` esta especializado para ejecutarse sobre el runtime LiteRT-LM de NPU en dispositivos MT6993, lo que implica un grafo compilado y optimizado para ese acelerador en lugar de pesos genericos.

## Capacidades
- Generacion de texto en local sobre NPU MediaTek MT6993 mediante el runtime LiteRT-LM.
- Inferencia con contexto de hasta 4096 tokens.
- Capacidades heredadas de Qwen3-1.7B (razonamiento, codigo, matematicas, multilingue): no verificadas ni documentadas para este artefacto concreto, por lo que deben considerarse no disponibles a efectos practicos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; se desconoce si el modo thinking del modelo base sobrevive a la compilacion.
- Restriccion operativa: solo se ejecuta en dispositivos MT6993 con el runtime LiteRT-LM de NPU.

## Casos de uso
- Aplicacion movil Tui AI: la model card indica que el artefacto se construyo para esta app; se usaria como motor de generacion de texto en dispositivo sobre NPU, reduciendo latencia y dependencia de red.
- Asistentes conversacionales offline en telefono: con 4096 tokens de contexto se pueden mantener conversaciones multi-turno medianas sin salir del dispositivo, util cuando no hay conectividad.
- Procesado de texto en el borde (edge) con privacidad: resumen o clasificacion de notas y mensajes del usuario ejecutados localmente en la NPU, evitando enviar datos a servicios externos.
- Autocompletado y redaccion en aplicaciones moviles: generacion de respuestas cortas o reescritura de texto donde el coste de red y la latencia importan mas que la calidad maxima.
- Prototipado de aplicaciones LiteRT-LM: sirve como ejemplo de referencia para compilar y empaquetar modelos Qwen3 para NPU MediaTek.
- Evaluacion de rendimiento en hardware MediaTek: util para medir throughput y consumo energetico de un LLM de 1,7B en NPU frente a CPU o GPU integrada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Hardware obligatorio: dispositivo con SoC MediaTek MT6993 y runtime LiteRT-LM de NPU; el modelo no esta pensado para ejecutarse en otro hardware.
- VRAM/RAM estimada: no disponible; el repositorio ocupa 1,8 GB, lo que da una referencia del espacio de almacenamiento necesario, no de memoria en ejecucion.
- GPU recomendadas: no aplica (orientado a NPU MediaTek); no se documentan GPU alternativas.
- Cabe en GPU de consumo: no disponible para este formato `.litertlm`, que no es un fichero GGUF ni safetensors estandar.
- Opciones de despliegue: LiteRT-LM sobre NPU MediaTek MT6993; vLLM, llama.cpp, Ollama o TGI no se indican como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| zelusmeetai/Qwen3-1.7B-LiteRT-MT6993 | 1,7B | 4096 | `.litertlm` | Apache-2.0 | Solo NPU MediaTek MT6993 / LiteRT-LM |
| Qwen/Qwen3-1.7B (modelo base) | 1,7B | no disponible | safetensors (modelo original) | Apache-2.0 | GPU/CPU con runtimes estandar |
| Otros empaquetados GGUF de Qwen3-1.7B | 1,7B | no disponible | GGUF | Apache-2.0 | llama.cpp y derivados |

Frente al modelo base, este artefacto cambia generalidad por optimizacion en un hardware concreto: pierde portabilidad y no ofrece datos de calidad propios. Frente a versiones GGUF del mismo modelo, ambas apuntan a la ejecucion local, pero este repositorio esta atado a NPU MediaTek y su runtime especifico.

## Limitaciones y advertencias
- Portabilidad nula a hardware distinto de MediaTek MT6993: no funciona en GPU NVIDIA, AMD, Apple o CPU convencionales segun la model card.
- No se publican benchmarks, evaluaciones ni datos de cuantizacion, por lo que la calidad real de este artefacto frente al modelo base es desconocida.
- No consta quien ni con que proceso se realizo la compilacion FINETUNE, ni su validacion.
- Riesgo de alucinacion inherente a un modelo de 1,7B en un contexto de 4096 tokens; no hay resultados que cuantifiquen su tasa de errores en lenguas distintas del ingles o en dominios especializados.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredarian los del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia (`LICENSE`) del repositorio y cumplir los terminos del modelo base.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: sin evidencia de uso o mantenimiento por parte de la comunidad.
- No se indica si funcionalidades del modelo base como el razonamiento con etiquetas think o el tool calling estan soportadas tras la compilacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zelusmeetai/Qwen3-1.7B-LiteRT-MT6993
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
