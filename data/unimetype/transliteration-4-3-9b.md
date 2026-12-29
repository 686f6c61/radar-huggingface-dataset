# UnimeType/Transliteration-4.3-9B

## Resumen

UnimeType Transliteration 4.3 9B es un modelo de generacion de texto especializado en transliteracion para metodos de entrada (IME) en dispositivo, desarrollado por UnimeType y construido como un ajuste fino sobre Qwen/Qwen3.5-9B. Su proposito es convertir texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, greeklish y otras romanizaciones) a la escritura nativa correspondiente en 12 idiomas y 13 modos de salida, manteniendo intactos terminos en ingles, identificadores, URLs, rutas de fichero y numeros.

El modelo se distribuye en formato MLX con cuantizacion de 6 bits, orientado a ejecucion local en Apple Silicon, con un tamano de repositorio de 7,3 GB. La relevancia actual radica en que permite una unica distribucion de teclado para todos los idiomas del usuario, sin cambiar de teclado entre aplicaciones, y resuelve la transliteracion de forma determinista y offline, sin depender de servicios en la nube.

La ficha se publica con fecha de creacion 2026-12-09 y ultima actualizacion 2026-12-29. El modelo cuenta con 50 descargas y 0 likes en el momento de la consulta, y la model card lo marca como una release superada (superseded), mantenida publica por compatibilidad hacia atras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el nombre comercial indica 9B, dato no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX); la familia oficial ofrece tambien BF16 Safetensors y GGUF Q4_K_M y Q8_0 en repositorios separados |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx, cuantizacion 6-bit) |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste fino de Qwen/Qwen3.5-9B en precision BF16 sin cuantizar, y posteriormente se distribuye en MLX con cuantizacion de 6 bits. La model card describe un entrenamiento SFT hibrido con enfoque en capacidades y sin muletas externas (capability-first anti-crutch), con una representacion equilibrada en cuatro vias: un 47,5 % de casos sin caracteres hanzi (representacion base o segmentacion silabica determinista), un 24,2 % de casos con lattice ruidoso o conflictivo que el modelo debe sobrescribir, y un 28,3 % de casos con lattice bigram limpio. El protocolo de conversion se denomina unimetype-convert-short-v3, con 0 tokens de system prompt, y admite entrada base o segmentada por silabas, ademas de soporte opcional de lattice de palabras bigram.

La innovacion tecnica destacable es la capacidad de funcionar de forma autonoma sin diccionario externo, recuperando pinyin difuso (pares como in/ing, en/eng, an/ang, zh/z, ch/c, sh/s, n/l, u/u con dieresis) y corrigiendo intercambios de teclas adyacentes (por ejemplo, zhegn a 正, kaung a 框, xign a 性, naincha a 奶茶). En los clientes de escritorio de UnimeType se combina con un lattice bigram local de 0,3 ms que aporta entre 13 y 16 puntos porcentuales de recall de homofonos, y el modelo puede sobrescribir candidatos erroneos del lattice usando el contexto circundante. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Transliteracion determinista de texto romanizado o ASCII a escritura nativa en 12 idiomas: chino pinyin, japones romaji (modos natural y kana), hindi hinglish, arabe arabizi, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de elementos inline: terminos en ingles, menciones con arroba, URLs, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Recuperacion de pinyin difuso y correccion de teclas adyacentes intercambiadas sin diccionario externo.
- Soporte opcional de lattice bigram de palabras para mejorar el recall de homofonos y la resolucion contextual de candidatos.
- Generacion de texto conversacional segun el pipeline declarado (text-generation).
- Capacidad multilingue limitada a los 12 idiomas listados; no se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- No se documenta soporte explicito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Escritura multilingue en un unico teclado: el usuario mantiene una distribucion ASCII limpia para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos y flujos de terminal o IDE, y convierte el texto romanizado a escritura nativa solo cuando lo desea. El modelo es adecuado porque la transliteracion es determinista y offline.
- Mensajeria entre aplicaciones: en Slack, Mail, WhatsApp, WeChat o LINE, el modelo convierte pinyin, romaji o arabizi en el punto de insercion sin cambiar de teclado ni de aplicacion, preservando terminos en ingles y menciones.
- Procesamiento de pinyin chino sin espacios: con el conjunto Holdout-Unspaced 41, la variante 9B alcanza un 43,9 % frente al 29,3 % de DeepSeek V4.1 Flash en la nube, lo que lo hace util para entrada continua de pinyin sin segmentacion manual.
- Edicion de codigo y documentacion tecnica: al preservar fragmentos de codigo, rutas de fichero y numeros, puede integrarse en flujos de escritura de documentacion o comentarios multilingues sin corromper identificadores.
- Entrada en dispositivos con recursos limitados: la familia ofrece niveles de 0,8B, 2B, 4B y 9B con huellas de memoria de aproximadamente 0,6-0,8 GB, 1,4-2,1 GB, 2,7-3,5 GB y 5,7-7,5 GB respectivamente, lo que permite elegir el nivel segun el hardware.
- Integracion en clientes IME de escritorio: mediante el lattice bigram local de 0,3 ms, los clientes de UnimeType pueden aumentar el recall de homofonos entre 13 y 16 puntos porcentuales y usar el contexto para descartar candidatos erroneos.
- Despliegue local en Apple Silicon: al estar distribuido en MLX 6-bit, se ejecuta en Mac con latencia P50 de 471 ms en M5 Pro para el nivel 9B.

## Benchmarks y rendimiento

La model card proporciona resultados de la suite ciega de 648 casos sin solapamiento y del conjunto Holdout-Unspaced 41. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Modelo | Suite ciega 648 casos | Holdout-Unspaced 41 | Latencia P50 (M5 Pro) |
|---|---|---|---|
| Transliteration-3.0-4B (MLX 6-bit) | 80,7 % | 41,5 % | 173 ms |
| Transliteration-3.0-4B (referencia) | 81,0 % | no disponible | no disponible |
| Transliteration-3.0-9B | no disponible | 43,9 % | 471 ms |
| Transliteration-3.0-0.8B | 70,7 % | no disponible | 67 ms |
| Transliteration-2.0-4B | 65,0 % | no disponible | no disponible |
| Transliteration-2.0-9B | 68,7 % | no disponible | no disponible |
| DeepSeek V4.1 Flash (nube) | no disponible | 29,3 % | no disponible |

Nota: los datos de la suite ciega corresponden a la familia 3.0; para el repositorio 4.3-9B no se publican resultados propios en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: la familia 3.0 declara huellas de 5,7-7,5 GB para el nivel 9B en MLX 6-bit; para el repositorio 4.3-9B el tamano del repo es de 7,3 GB, dato no verificado como requisito de inferencia.
- GPU recomendadas: Apple Silicon para MLX 6-bit; para BF16 Safetensors y GGUF se ofrecen repositorios separados orientados a PyTorch, vLLM, llama.cpp, LM Studio y Ollama, sin GPUs concretas listadas.
- Cabe en GPU de consumo: no disponible de forma explicita; el nivel 0,8B (0,6-0,8 GB) y el 2B (1,4-2,1 GB) son los candidatos para hardware de consumo segun las huellas declaradas.
- Opciones de despliegue: MLX (este repositorio), PyTorch y vLLM con BF16 Safetensors, llama.cpp, LM Studio y Ollama con GGUF Q4_K_M y Q8_0; existe un kit de inferencia local y Modelfiles de Ollama en GitHub.
- Latencia y throughput: P50 de 471 ms en M5 Pro para el nivel 9B; 173 ms para 4B; 106 ms para 2B; 67 ms para 0,8B. No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnimeType Transliteration 4.3 9B (este) | no disponible (nombre comercial 9B) | no disponible | no disponible para esta version | apache-2.0 | MLX 6-bit en Hugging Face |
| UnimeType Transliteration 3.4 4B | no disponible (nombre comercial 4B) | no disponible | 74,0 % en 12 idiomas, 0 danados, la mitad de RAM | no disponible | Hugging Face |
| UnimeType Transliteration 3.5-zh-9B | no disponible (nombre comercial 9B) | no disponible | flagship, supera a DeepSeek V4.1 Flash en chino | no disponible | Hugging Face |
| DeepSeek V4.1 Flash | no disponible | no disponible | 29,3 % en Holdout-Unspaced 41 | no disponible | nube |

La model card recomienda migrar a Transliteration-3.4-4B para 12 idiomas y a Transliteration-3.5-zh-4B o 3.5-zh-9B para chino e ingles, lo que situa a este repositorio como una release superada.

## Limitaciones y advertencias

- Release superada: la model card indica que se mantiene publica por compatibilidad hacia atras y recomienda versiones mas recientes (3.4-4B para 12 idiomas; 3.5-zh-4B y 3.5-zh-9B para chino e ingles).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; el modelo es determinista para transliteracion, pero no se aportan datos sobre generacion libre.
- Limitaciones de contexto o idioma: cobertura limitada a 12 idiomas y 13 modos de salida; no se documenta longitud de contexto.
- Restricciones de licencia: apache-2.0, sin restricciones comerciales documentadas adicionales.
- Caveats para produccion: el recuento de parametros no esta verificado y el nombre comercial 9B no debe usarse para inferir tamano de pesos ni VRAM; el formato es MLX 6-bit y requiere Apple Silicon salvo que se use otro repositorio de la familia.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para tareas de ese tipo sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/UnimeType/Transliteration-4.3-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Release recomendada 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Release recomendada chino rapida: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Release recomendada chino flagship: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Repositorio MLX 6-bit 9B de la familia 3.0: https://huggingface.co/UnimeType/Transliteration-3.0-9B
- Repositorio BF16 Safetensors 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-Safetensors
- Repositorio GGUF 9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
- Repositorios 0.8B, 2B y 4B: https://huggingface.co/UnimeType/Transliteration-3.0-0.8B, https://huggingface.co/UnimeType/Transliteration-3.0-2B, https://huggingface.co/UnimeType/Transliteration-3.0-4B
- Kit de inferencia local, Modelfiles de Ollama y especificacion short-v3: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download
- Sitio de UnimeType: https://unimetype.com/
