# yunsooJ/Qwen4-35B-A3B-abliterated-multilingual-nf4-onw

## Resumen

Qwen4-35B-A3B-abliterated-multilingual-nf4-onw es una compilacion cuantizada y modificada del modelo Qwen4-35B-A3B de Alibaba Cloud, empaquetada especificamente para ejecutarse sobre la NPU integrada de los procesadores Intel Core Ultra Lunar Lake (NPU 4000) y Panther Lake (NPU 5010). El autor, yunsooJ, parte de la conversion NF4/INT8 realizada por ryugyosoft para el motor onw y le aplica dos parches LoRA fusionados de forma quirurgica: una ablacion de rechazo (abliteration) procedente de SC117 y una correccion multilingue global de LPFchan.

El modelo base es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, combinando 30 capas Gated DeltaNet con 10 capas de atencion completa con atencion dispersa QSA, 256 expertos enrutados con top-8 mas un experto compartido, Hyper-Connections de cuatro flujos y un codificador de vision ViT de 27 capas. Soporta contexto de hasta 131.072 tokens y entrada de imagen y texto.

La relevancia de esta ficha radica en que demuestra un flujo de trabajo de cuantizacion extrema (INT4/NF4/INT8) orientado a hardware de consumo con NPU, manteniendo capacidades multimodales y de contexto largo, y en que documenta con detalle la verificacion de la fusion de pesos. Es un artefacto muy especializado: solo funciona con el motor onw y con NPU Intel de generacion Lunar Lake o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (Gated DeltaNet + Gated Full Attention con QSA, MoE, Hyper-Connections) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 131.072 tokens (128K) |
| Tipos de cuantizacion | Expertos enrutados INT4 asimetrico rotado; DeltaNet y expertos compartidos NF4 GPTQ rotado; atencion, Hyper-Connections, LM Head y vision INT8; tabla PLE IQ4_NL |
| Idiomas soportados | en, ko, ja, zh y multilingue (60+ idiomas segun la correccion LPFchan) |
| Licencia | Apache 2.0 |
| Formato de pesos | openvino (binarios .bin/.xml, qsa.npz, mtp_*), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe del Qwen4-35B-A3B original: una mezcla de expertos con 256 expertos enrutados (top-8) mas un experto compartido, distribuida en 30 capas Gated DeltaNet (modelo de espacio de estados con compuerta) y 10 capas de atencion completa que emplean atencion dispersa QSA. Incorpora Hyper-Connections de cuatro flujos, una tabla PLE de n-gramas y un codificador de vision ViT de 27 capas para entrada image-text-to-text. El contexto maximo es de 131.072 tokens con cache KV INT8 paginada de aproximadamente 1,4 GB a 128K.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Lo que si documenta esta ficha es el post-entrenamiento aplicado por el autor: una fusion de dos LoRA directamente sobre los pesos cuantizados. La ablacion P3 Rank-2 de SC117 se fusiono en 78 escritores residuales de capas intermedias (L8-L33): 20 matrices ssm_out (NF4 rotado), 6 attn_output (INT8), 26 ffn_down_shexp (NF4 rotado) y 6.656 ffn_down_exps de expertos enrutados (INT4 asimetrico rotado). La correccion multilingue Global v3.2 Rank-37 de LPFchan se fusiono en el lm_head INT8 (248.320 x 2.048). La verificacion reporta ratios de proyeccion entre 0,603 y 0,624 sin valores atipicos, y un error maximo de recuantizacion de logits de 0,00072.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 128K tokens.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Entrada multimodal image-text-to-text mediante codificador ViT de 27 capas (vision a 512x512).
- Capacidades multilingues reforzadas: eliminacion de filtraciones de chino simplificado, japones, caracteres corruptos (U+FFFD) y ingles en salidas en coreano, japones y mas de 60 idiomas.
- Soporte de decodificacion especulativa mediante MTP (multi-token prediction) incluido en los pesos.
- Atencion dispersa QSA para gestion eficiente de contexto largo.
- API compatible con OpenAI y con Anthropic Messages a traves del servidor onw.
- Comportamiento "abliterated": se ha atenuado el rechazo del modelo base ante ciertas solicitudes.

No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en coreano o japones: el parche multilingue de LPFchan elimina la mezcla de caracteres CJK no deseados y glifos corruptos, lo que lo hace adecuado para atencion al usuario en esos idiomas sobre hardware de consumo.
- Procesamiento de documentos largos en el dispositivo: con 128K de contexto y cache KV INT8 de ~1,4 GB, permite resumir o consultar contratos, informes o transcripciones sin enviar datos a la nube.
- Analisis de imagenes en local: el codificador ViT a 512x512 permite describir capturas, extraer texto de imagenes o responder preguntas sobre ellas en un portatil con NPU Lunar Lake.
- Despliegue de privacidad por diseno: al ejecutarse en la NPU integrada con API local, encaja en escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, sector publico).
- Prototipado de agentes y pipelines conversacionales: la API compatible con OpenAI y Anthropic permite integrarlo en frameworks existentes sin adaptadores propios.
- Experimentacion en investigacion de cuantizacion: sirve como referencia reproducible de fusion de LoRA sobre pesos INT4/NF4/INT8 con verificacion numerica documentada.
- Generacion de contenido creativo sin restricciones fuertes: el caracter abliterated reduce los rechazos, util para escritura de ficcion o guiones en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: Intel Core Ultra Lunar Lake (NPU 4000) o Panther Lake (NPU 5010) o superior. Los pesos NF4 requieren NPU 4000 o posterior.
- Memoria: en sistemas Windows 11 de 32 GB, WDDM limita la memoria fijada a la NPU a ~50% de la RAM fisica (~15,8 GB); se recomienda `ONW_EXPERT_GB=11` o `12` para evitar `ZE_RESULT_ERROR_DEVICE_LOST`. En sistemas de 64 GB se puede dejar sin definir para mantener el 100% de los expertos en RAM.
- Tamano del repositorio: 31,1 GB.
- Motor de inferencia: exclusivamente onw v3.11.0 o superior (no compatible con vLLM, llama.cpp, Ollama ni TGI).
- No cabe en GPU consumer convencional: el formato openvino esta pensado para NPU Intel, no para CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (yunsooJ) | 35B totales / ~3B activos | 128K | openvino, NPU Intel Lunar Lake+ | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 128K | safetensors, GPU | Apache 2.0 | Hugging Face |
| ryugyosoft/Qwen4-35B-A3B-nf4-onw | 35B totales / ~3B activos | 128K | openvino, NPU Intel | Apache 2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | no disponible | GGUF, CPU/GPU | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Dependencia total del motor onw y de NPU Intel Lunar Lake o superior: no es ejecutable en GPU NVIDIA, AMD ni en CPU convencional.
- La ablacion elimina parte de los mecanismos de rechazo del modelo base, lo que puede producir contenido inapropiado o danoso sin filtro; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad tras la fusion.
- La correccion multilingue se valido principalmente en coreano y japones; el comportamiento en otros idiomas de los 60+ declarados no esta cuantificado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de la comunidad.
- No se documenta soporte de tool calling ni de agentes multi-paso; conviene verificarlo antes de disenar pipelines que dependan de ello.
- La licencia Apache 2.0 se hereda de las fuentes originales, pero el uso comercial debe revisarse tambien contra los terminos del modelo base Qwen y del motor onw.
- El contexto de 128K en sistemas de 32 GB requiere ajustar `ONW_EXPERT_GB`, lo que reduce el numero de expertos residentes y puede afectar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunsooJ/Qwen4-35B-A3B-abliterated-multilingual-nf4-onw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion NF4 y motor onw: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
- Motor onw: https://huggingface.co/ryugyosoft/onw
- LoRA de ablacion: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
