# seinsui/mintdell-halo-3

## Resumen

MintDell Halo 3 (Run-002) es un adaptador LoRA de tipo PEFT desarrollado por el usuario seinsui sobre el modelo base Qwen2.5-Coder-7B-Instruct. Se trata de un ajuste fino experimental orientado a tareas de codigo, conversacion, analisis, diseno y ciencia, distribuido como adaptador separado (0,2 GB) que requiere cargar el modelo base de 7.000 millones de parametros para funcionar. El proyecto se presenta como una version preliminar ("pre-release") con builds cuantizados GGUF planificados en un repositorio aparte.

El adaptador se entreno durante una epoca sobre 1.648 ejemplos con QLoRA de 4 bits (NF4), rango 16, alpha 32 y longitud maxima de secuencia de 2.048 tokens. La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes en Hugging Face, su evaluacion es interna y no verificada de forma independiente, y los propios responsables del proyecto reconocen que las puertas de calidad de codigo y velocidad en portatil siguen abiertas. Es util como ejemplo de flujo de trabajo QLoRA de bajo coste, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) con adaptador LoRA acoplado |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,2 GB en disco (parametros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en el entrenamiento del adaptador; la longitud nativa del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (QLoRA); build GGUF Q4_K_M mencionado; otros formatos no disponibles |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA en subcarpeta `adapter-run002`); GGUF planificado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros especializado en codigo. El ajuste se realizo con QLoRA en precision de 4 bits (NF4), rango 16, alpha 32 y una longitud maxima de secuencia de 2.048 tokens, durante una sola epoca sobre 1.648 ejemplos. El conjunto de datos se sometio a comprobaciones de duplicados, fuga de evaluacion, secretos, problemas de licencia y ejemplos de Python fallidos, con un hash SHA-256 registrado (`69ca32be39401de236179537781e3faf4b6f32541b187f94521a52131f0dd303`).

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales en la informacion disponible. Tampoco se detallan innovaciones tecnicas propias: el interes del proyecto reside en el proceso de entrenamiento reproducible y en las comprobaciones de calidad del dataset, no en una arquitectura novedosa. El adaptador modifica el modelo base de Qwen, y la licencia Apache 2.0 incluye un archivo NOTICE con la atribucion correspondiente.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat del modelo base.
- Generacion y asistencia en codigo, con enfasis declarado en tareas de construccion y formato de proyecto.
- Razonamiento analitico y cientifico, aunque con rendimiento debil segun la evaluacion interna.
- Tareas de diseno y analisis, con mejora marginal respecto al modelo base.
- Capacidad anti-alucinacion mejorada respecto al base en el conjunto de evaluacion interno (16/20 frente a 4/20).
- Soporte multilingue limitado a ingles e indonesio.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Prototipado de asistentes de codigo en entornos de investigacion: el adaptador puede integrarse con `transformers` y `peft` para experimentar con ajustes de bajo coste sobre Qwen2.5-Coder-7B-Instruct sin reentrenar el modelo completo.
- Generacion de scripts Python con validacion posterior: adecuado para tareas de formato de proyecto siempre que el codigo generado se revise, dado que la evaluacion interna reporta 29/40 en la categoria de codigo.
- Experimentos academicos de QLoRA: el proyecto documenta hiperparametros, hash del dataset y comprobaciones de calidad, lo que lo convierte en una referencia reproducible para estudiar flujos de ajuste fino.
- Chat conversacional en ingles o indonesio: el rendimiento en la categoria Chat (24/30) es el mas solido del adaptador y permite conversaciones sencillas con contexto moderado.
- Filtrado de respuestas con menor tasa de fabricacion: la mejora en anti-alucinacion (16/20) lo hace util como banco de pruebas para tecnicas de mitigacion, no como solucion en produccion.
- Evaluacion comparativa de adaptadores LoRA: sirve como caso de estudio para medir el impacto de un ajuste pequeno (1.648 ejemplos) frente al modelo base en un conjunto de tareas fijo.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la evaluacion interna del proyecto sobre 180 tareas, no verificada de forma independiente:

| Dominio | Base | Run-002 |
|---|---:|---:|
| Codigo | 7/40 | 29/40 |
| Analisis | 0/30 | 2/30 |
| Diseno | 1/30 | 7/30 |
| Ciencia | 0/30 | 14/30 |
| Chat | 23/30 | 24/30 |
| Anti-alucinacion | 4/20 | 16/20 |
| Total | 35/180 | 92/180 |

El propio autor advierte de que la puntuacion de codigo es un proxy del requisito de formato de construccion del proyecto y que dicho requisito no se ha establecido de forma independiente. El rendimiento en analisis es debil (2/30). No hay resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. En velocidad, el build Q4_K_M genero 3,91 tokens por segundo en caliente sobre un portatil Axioo HYPE 5 de 16 GB de RAM, con un consumo de 5,1 GB de RAM.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade una sobrecarga minima; el modelo base de 7B en FP16 requiere aproximadamente 14-16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 4-5 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para FP16; RTX 3090/4080 o inferiores con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en tarjetas de 8 GB o superiores; el build Q4_K_M uso 5,1 GB de RAM en CPU.
- Opciones de despliegue: `transformers` + `peft` + `accelerate` (documentado en la model card); GGUF planificado para llama.cpp, Ollama u otros motores compatibles.
- Latencia y throughput: 3,91 tokens por segundo en caliente con Q4_K_M sobre el portatil de referencia (16 GB de RAM, CPU); el rendimiento en GPU no esta documentado.
- La configuracion de 8 GB se probo en una maquina virtual con memoria limitada, no en un portatil fisico de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MintDell Halo 3 (Run-002) | 7B base + LoRA | 2.048 en entrenamiento | 92/180 en evaluacion interna propia | Apache 2.0 | Adaptador PEFT; GGUF planificado |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en la informacion | 35/180 en la misma evaluacion interna | Apache 2.0 | Modelo completo en Hugging Face |
| Otros adaptadores LoRA sobre Qwen2.5-Coder | No disponible | No disponible | No disponible | Variable | No disponible |

La comparativa directa con el modelo base muestra una mejora de 35 a 92 tareas superadas sobre 180, pero se trata de una evaluacion disenada por el propio proyecto y no de benchmarks estandar. No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede producir salidas incorrectas o fabricadas y que su comportamiento varia con el prompt y la configuracion de decodificacion.
- Rendimiento debil en analisis (2/30) y limitado en diseno (7/30) y ciencia (14/30) segun la evaluacion interna.
- La puntuacion de codigo no garantiza el cumplimiento del requisito de formato de construccion del proyecto; validar todo codigo generado.
- Contexto de entrenamiento limitado a 2.048 tokens; el comportamiento con secuencias mas largas no esta documentado.
- Idiomas restringidos a ingles e indonesio; no se documenta soporte de castellano.
- Licencia Apache 2.0 con atribucion obligatoria a Qwen mediante archivo NOTICE; revisar los terminos antes de uso comercial.
- Estado pre-release con 0 descargas y 0 likes; las puertas de calidad de codigo y velocidad en portatil siguen abiertas segun el autor.
- No es un dispositivo medico y no debe usarse para diagnosticar ni tomar decisiones medicas.
- Requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct; no es un modelo autonomo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/seinsui/mintdell-halo-3
- Repositorio GGUF planificado: https://huggingface.co/seinsui/mintdell-halo-3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
