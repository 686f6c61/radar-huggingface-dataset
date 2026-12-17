# UGREENDEV/RK1828-LLM-Meta-Llama-3-8B-Instruct

## Resumen

UGREENDEV/RK1828-LLM-Meta-Llama-3-8B-Instruct es una conversion a formato RKNN del modelo Meta Llama 3 8B Instruct, publicada por UGREENDEV para su ejecucion sobre el chip RK1828 (NPU de Rockchip). No es un modelo entrenado desde cero, sino un artefacto de despliegue: pesos cuantizados en w4a16 (4 bits de peso, 16 bits de activacion) empaquetados para el runtime RKNN v1.1.0, con una longitud de contexto configurada de 4096 tokens y KVCache en fp16.

El repositorio ocupa 5.6 GB e incluye la licencia del modelo original, avisos de atribucion, manifiestos `config.json`, sumas SHA-256 y documentacion en ingles y chino. Su relevancia es acotada pero practica: permite ejecutar un LLM de 8B en hardware de borde con NPU dedicada, algo que interesa a desarrolladores de dispositivos embebidos que necesitan inferencia local sin GPU de escritorio.

No hay informacion publicada sobre el proceso de conversion, la perdida de calidad respecto al modelo original ni resultados de evaluacion tras la cuantizacion. La licencia es "other", heredada de la Meta Llama 3 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Meta Llama 3 8B Instruct) |
| Parametros totales | 8B (modelo base); no disponible el conteo exacto tras conversion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (4k) segun configuracion publicada |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | no disponible en la ficha; el modelo base Llama 3 esta orientado a multilingue (8 idiomas oficiales) |
| Licencia | other (Meta Llama 3 Community License Agreement) |
| Formato de pesos | RKNN (runtime v1.1.0); tags del repo incluyen gguf y rknn |
| Chips soportados | RK1828 |
| Nucleos NPU | 8 |
| Runtime RKNN | v1.1.0 |
| Tamano del repositorio | 5.6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Meta Llama 3 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de 128k entradas, entrenado por Meta con datos mayoritariamente en ingles y ajustado con instrucciones y RLHF. Sobre esa base, UGREENDEV ha realizado una conversion a RKNN para el chip RK1828, aplicando cuantizacion w4a16 y fijando el contexto a 4096 tokens con KVCache en fp16.

No se documenta en la informacion disponible el pipeline de conversion, el numero de tokens usados en el ajuste posterior (si lo hubo), ni si se aplico calibracion especifica para la cuantizacion w4a16. Tampoco se detalla si el artefacto conserva exactamente el comportamiento del modelo original o si hay degradacion medible. La unica innovacion tecnica explicita es el empaquetado para NPU RK1828 con 8 nucleos y runtime RKNN v1.1.0.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredado de Llama 3 8B Instruct.
- Razonamiento y respuesta a instrucciones en ingles principalmente; capacidades multilingues del modelo base no verificadas en este artefacto.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no disponible de forma explicita en la ficha; depende del runtime RKNN y de la capa de aplicacion.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo "thinking": no disponible.
- Vision y audio: no soportados (modelo solo de texto).
- Ejecucion local en NPU RK1828 con contexto de 4096 tokens.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede gestionar dialogos multi-turno dentro de una ventana de 4096 tokens, adecuado para interfaces de voz o chat en hardware con NPU RK1828 sin conexion a la nube.
- Generacion de texto en equipos industriales o IoT: resumenes de registros, respuestas a consultas tecnicas y clasificacion de incidencias en local, aprovechando la cuantizacion w4a16 para reducir huella de memoria.
- Automatizacion de soporte en kioscos o terminales: respuestas a preguntas frecuentes con contexto de hasta 4k tokens, donde la latencia local y la privacidad de los datos son criticas.
- Generacion de codigo asistida en entornos de desarrollo embebido: el modelo base tiene capacidad de codigo; en RK1828 se usaria para autocompletado o explicacion de fragmentos en herramientas locales.
- Procesamiento de documentos cortos: extraccion de informacion y resumenes de contratos, correos o informes que quepan en 4096 tokens, ejecutados en el dispositivo.
- Prototipado de agentes locales: combinado con una capa de orquestacion externa, el modelo puede actuar como planificador en tareas de varios pasos, aunque el soporte nativo de tool calling no esta documentado en este artefacto.
- Educacion y tutoria offline: explicaciones y ejercicios generados en dispositivos sin conectividad, con el limite de contexto de 4k tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones tras la cuantizacion w4a16 para este artefacto RKNN.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 5.6 GB; con cuantizacion w4a16 y KVCache fp16 se espera una huella en torno a 5-6 GB, aunque no se publica una cifra oficial de memoria en ejecucion.
- GPU recomendadas: no aplica; el artefacto esta disenado para NPU RK1828, no para GPU convencionales.
- Compatibilidad con GPU consumer: no disponible; el formato RKNN no es ejecutable en RTX 4090, A100 ni H100 sin reconversion.
- Opciones de despliegue: runtime RKNN v1.1.0 sobre chip RK1828, con verificacion previa mediante `rknn-smi -v`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito de verificacion: ejecutar `sha256sum -c SHA256SUMS` en el directorio de configuracion antes del despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-Meta-Llama-3-8B-Instruct | 8B | 4096 | RKNN (w4a16) | other (Llama 3) | Hugging Face, 249 descargas |
| Meta Llama 3 8B Instruct (original) | 8B | 8192 | safetensors | Llama 3 Community License | Hugging Face / ModelScope |
| Llama 3.1 8B Instruct | 8B | 128k | safetensors, GGUF | Llama 3.1 Community License | Hugging Face |
| Qwen2.5 7B Instruct | 7B | 128k | safetensors, GGUF | Apache 2.0 (segun variante) | Hugging Face |

La comparativa se limita a parametros, contexto, formato y licencia; no hay datos de rendimiento publicados para el artefacto RKNN que permitan comparar calidad de salida.

## Limitaciones y advertencias

- El artefacto solo funciona en chip RK1828 con runtime RKNN v1.1.0; no es portable a GPU ni a CPU sin reconversion.
- La cuantizacion w4a16 puede degradar la calidad respecto al modelo original; no se publican evaluaciones que cuantifiquen la perdida.
- Contexto limitado a 4096 tokens, inferior a los 8192 del Llama 3 8B Instruct original y muy por debajo de los 128k de Llama 3.1.
- Riesgo de alucinacion inherente al modelo base y potencialmente amplificado por la cuantizacion.
- Sesgos conocidos del modelo base Llama 3 (datos de entrenamiento mayoritariamente en ingles, sesgos de genero, raza y dominio).
- Licencia "other" sujeta a la Meta Llama 3 Community License Agreement y a los terminos del RKNN Toolkit y RKNN Runtime; es necesario revisar `LICENSE`, `Notice` y `USE_POLICY.md` antes de uso comercial.
- Idiomas soportados no documentados en la ficha; el rendimiento en castellano no esta verificado.
- Soporte de tool calling y agentes no documentado de forma explicita.
- Repositorio con pocas descargas (249) y sin likes; madurez y soporte comunitario limitados.
- Es obligatorio verificar las sumas SHA-256 antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Meta-Llama-3-8B-Instruct
- Modelo base en ModelScope: https://modelscope.cn/models/LLM-Research/Meta-Llama-3-8B-Instruct
- Documentacion de configuracion: `Meta-Llama-3-8B-Instruct-w4a16-8-4096/README.md` dentro del repositorio
- Licencia y atribucion: `LICENSE`, `Notice` y `USE_POLICY.md` en la raiz del repositorio
