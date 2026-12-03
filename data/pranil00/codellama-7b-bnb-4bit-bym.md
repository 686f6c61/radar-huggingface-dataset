# pranil00/codellama-7b-bnb-4bit-BYM

## Resumen

codellama-7b-bnb-4bit-BYM es una variante "abliterada" del modelo Code Llama 7B de Meta, publicada por el usuario pranil00. El modelo parte de la version cuantizada a 4 bits de Unsloth (unsloth/codellama-7b-bnb-4bit) y le aplica una tecnica de ablacion de direcciones de rechazo mediante el framework break-your-model, que elimina matematicamente los comportamientos de negativa y censura del modelo base. El resultado es un modelo de generacion de codigo sin los mecanismos de rechazo internos del original.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de bajo uso (54 descargas, 0 likes) orientado a investigacion sobre tecnicas de abliteration y representation engineering, no a produccion. El autor declara que la ablacion no degrada el rendimiento en razonamiento, matematicas o codigo, aunque no aporta evidencias independientes que lo respalden.

Arquitectonicamente hereda todo del Code Llama 7B original: un transformer decoder-only de 7.000 millones de parametros con contexto de 16.384 tokens, especializado en generacion de codigo. La intervencion del autor se limita a un adaptador PEFT y a un artefacto GGUF cuantizado a q4_k_m.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Code Llama 7B) |
| Parametros totales | 7.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (heredada de Code Llama 7B; no confirmado en la model card) |
| Tipos de cuantizacion | 4 bits (bitsandbytes) en el modelo base; GGUF q4_k_m en el artefacto publicado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors / model.safetensors) y GGUF (q4_k_m) |

## Arquitectura y entrenamiento

El modelo base es Code Llama 7B, un transformer decoder-only derivado de Llama 2 y especializado en codigo mediante entrenamiento continuo sobre un corpus de codigo publico. El repositorio de origen (unsloth/codellama-7b-bnb-4bit) aplica cuantizacion de 4 bits con bitsandbytes para reducir requisitos de memoria.

Sobre esa base, el autor aplica Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, una tecnica de representation engineering que identifica y elimina las direcciones latentes asociadas a comportamientos de rechazo. Segun la model card, la intervencion se implementa como un adaptador PEFT (adapter_model.safetensors) y se ejecuta en 3.540,3 segundos en local. El autor reporta una divergencia KL de 0,0959 sobre tareas inocuas (umbral autoimpuesto de 0,20) y una reduccion de la tasa de rechazo ante prompts daninos de 1/100 a 2/100, cifras que no cuentan con validacion externa. No se especifica el volumen de datos de entrenamiento ni la composicion del dataset de ablacion.

## Capacidades

- Generacion de codigo en multiples lenguajes, heredada de Code Llama 7B.
- Relleno de codigo (infilling) y finalizacion de fragmentos, segun las capacidades del modelo base.
- Razonamiento y matematicas a nivel basico, propio de un modelo de 7B.
- Generacion de texto general sin los rechazos del modelo original (comportamiento "uncensored" declarado por el autor).
- Despliegue local via llama.cpp, Ollama y Transformers con PEFT.
- Servidor compatible con la API de OpenAI mediante llama-server.
- Soporte de tool calling: no disponible.
- Capacidades multimodales: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion en representation engineering: el modelo sirve como caso de estudio para medir el efecto de la ablacion de direcciones de rechazo sobre las capacidades del modelo base, comparando las salidas antes y despues de la intervencion.
- Generacion de codigo en entornos aislados: util para autocompletar y generar fragmentos de codigo en herramientas de desarrollo locales sin conexion, aprovechando el GGUF q4_k_m y llama.cpp.
- Analisis de seguridad y reversing: el autor plantea prompts sobre ingenieria inversa de binarios; el modelo puede asistir en la explicacion de tecnicas de analisis en contextos de auditoria autorizados.
- Prototipado de asistentes de codigo sin filtros: para experimentar con pipelines de generacion donde los rechazos del modelo base interrumpen el flujo, siempre en entornos controlados.
- Despliegue en hardware de consumo: con el GGUF de 4 bits puede ejecutarse en CPU o Apple Silicon mediante llama.cpp u Ollama, lo que permite pruebas locales sin GPU dedicada.
- Evaluacion comparativa de tecnicas de abliteration: como referencia para contrastar ARA con otras tecnicas (por ejemplo, ablacion de una sola direccion) sobre el mismo modelo base.

## Benchmarks y rendimiento

La model card incluye una "scorecard" de ablacion, no benchmarks estandar de capacidad:

| Metrica | Baseline | Modelo ablacionado | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 1/100 | 2/100 | Reduccion del -100,0 % (cifra del autor, incoherente con los valores) |
| Divergencia KL en tareas inocuas | 0,0000 | 0,0959 | Bajo el umbral de 0,20 |
| Estrategia de optimizacion | — | adapter | "Zero Degradation" (sin datos que lo respalden) |
| Tiempo de optimizacion | — | 3.540,3 s | Ejecucion local |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de la scorecard son declaraciones del autor sin verificacion independiente y presentan inconsistencias internas.

## Requisitos de hardware

- VRAM estimada: en torno a 4-5 GB para el GGUF q4_k_m; unos 4-5 GB para la version de 4 bits en Transformers, mas overhead del adaptador PEFT.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); A100 y H100 sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas; tambien en CPU y Apple Silicon via llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT. vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| codellama-7b-bnb-4bit-BYM | 7B | 16.384 (heredado) | Apache 2.0 | Ablacionado, artefacto experimental, 54 descargas |
| Code Llama 7B (Meta) | 7B | 16.384 | Llama 2 Community License | Modelo original con filtros de seguridad; mayor ecosistema y soporte |
| Qwen2.5-Coder 7B | 7B | 32.768 (ampliable) | Apache 2.0 | Mejor rendimiento en codigo segun benchmarks publicos; alternativa actual |
| DeepSeek-Coder 6.7B | 6,7B | 16.384 | DeepSeek License | Especializado en codigo, con restricciones de uso comercial |

## Limitaciones y advertencias

- La eliminacion de los mecanismos de rechazo implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Las cifras de la scorecard del autor son incoherentes (una reduccion del -100 % con tasas de 1/100 y 2/100) y no estan verificadas de forma independiente.
- El modelo base Code Llama 7B esta desactualizado frente a alternativas actuales de 7B en generacion de codigo.
- Riesgo de alucinacion elevado en un modelo de 7B, especialmente en APIs y librerias recientes.
- Idiomas soportados no documentados; el modelo base esta optimizado para ingles y codigo.
- Licencia Apache 2.0 declarada, pero conviene verificar la compatibilidad con la licencia del modelo base original de Meta antes de uso comercial.
- Artefacto de muy bajo uso (54 descargas, 0 likes) y creado recientemente; sin garantias de mantenimiento.
- El codigo de ejemplo de la model card contiene errores de indentacion en Python.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/codellama-7b-bnb-4bit-BYM
- Modelo base (Unsloth): https://huggingface.co/unsloth/codellama-7b-bnb-4bit
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Code Llama (Meta): https://huggingface.co/codellama/CodeLlama-7b-hf
