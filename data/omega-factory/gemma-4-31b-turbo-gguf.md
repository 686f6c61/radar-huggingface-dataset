# Omega-Factory/Gemma-4-31B-Turbo-GGUF

## Resumen

Gemma-4-31B-Turbo-GGUF es una compilación cuantizada y estructuralmente comprimida del modelo denso multimodal google/gemma-4-31b, publicada por Omega-Factory. El artefacto empaqueta el modelo en formato GGUF (variantes Q2_K, Q4_K_M y Q8_0) junto con un proyector de visión BF16 (mmproj) para conservar la capacidad image-text-to-text del modelo base. La reduccion de huella es notable: se pasa de 61,41 GB en BF16 a 21,33 GB en Q4_K_M, un 65,3 % menos.

La particularidad tecnica no es solo la cuantizacion: el autor aplica una compresion estructural del MLP que reduce el ancho intermedio de 21.504 a 18.432 (72 x 256, alineado a QK_K), eliminando aproximadamente 2,97 mil millones de parametros y dejando el total en unos 28,30 B. Segun la model card, esta compresion se valida con evaluaciones emparejadas (McNemar) contra el BF16 base en ARC-MC, GSM8K y MATH-500, con intervalos de confianza al 95 %.

El modelo resulta relevante para despliegues locales y en hardware de gama consumer-alta donde un Gemma 4 de 31 B en BF16 no cabe, pero una variante de 21 GB en Q4_K_M si. La licencia Apache 2.0 declarada facilita el uso comercial, aunque conviene verificar la licencia efectiva del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso + encoder de vision (Gemma 4 31B) |
| Parametros totales | 28,30 B (comprimido estructuralmente desde 31,27 B; -2,97 B en MLP) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (16,98 GB), Q4_K_M (21,33 GB), Q8_0 (29,48 GB); proyector de vision en BF16 |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 separado |
| Ancho intermedio MLP | 18.432 (comprimido desde 21.504) |
| Modelo base | google/gemma-4-31b (rev 5bbc2fb1c1b2) |
| Tamano del repo | 69,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 31B de Google: un transformer denso con un tower de vision acoplado mediante un proyector multimodal. Omega-Factory no reentrena ni aplica RLHF/DPO adicional; su aportacion es una compresion estructural del MLP (reduccion del ancho intermedio a 18.432, alineado a bloques QK_K) combinada con cuantizacion GGUF en tres niveles. El proyector de vision se mantiene intacto en BF16 para preservar la fidelidad visual.

La validacion se realiza mediante evaluaciones emparejadas item a item con test de McNemar sobre 200 preguntas por benchmark, comparando cada variante cuantizada contra el BF16 base. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni innovaciones como decodificacion especulativa o atencion lineal; esos datos corresponden al modelo base y no se detallan aqui.

## Capacidades

- Generacion de texto y razonamiento general en ingles.
- Razonamiento matematico (GSM8K, MATH-500) con degradacion acotada segun cuantizacion.
- Comprension de imagenes mediante el proyector mmproj BF16 (pipeline image-text-to-text).
- Inferencia local via llama.cpp, llama-server (API compatible con OpenAI) y Ollama.
- Soporte multimodal en llama.cpp a traves de `llama-mtmd-cli` con `--mmproj`.
- No se documenta en la informacion disponible soporte explicito de tool calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Asistente multimodal local: describir o analizar imagenes con `llama-mtmd-cli` usando Q4_K_M y el mmproj BF16, en equipos con 24 GB de VRAM.
- Servicio de inferencia compatible con OpenAI: desplegar `llama-server` en puerto local para integrarlo en aplicaciones existentes que ya consumen la API de OpenAI.
- Razonamiento matematico en produccion con recursos limitados: usar Q4_K_M, que mantiene 83 % en GSM8K y 34 % en MATH-500, adecuado para asistentes de resolucion de problemas con tolerancia a pequenas perdidas.
- Procesamiento de documentos con imagenes en pipelines internos: extraer descripciones o resumenes de capturas y diagramas sin enviar datos a la nube.
- Prototipado rapido en portatiles con GPU consumer: Q2_K (16,98 GB) permite experimentar con el modelo completo en hardware de gama alta consumer, aceptando una degradacion de 4,5-5,5 pp.
- Evaluacion comparativa de cuantizaciones: el repo incluye hashes SHA-256 y resultados emparejados que permiten reproducir el analisis de degradacion por nivel de cuantizacion.
- Despliegue en edge con restricciones de disco: Q2_K reduce la huella a 16,98 GB, util para entornos con almacenamiento limitado.

## Benchmarks y rendimiento

| Variante | Tamano disco | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|---:|
| Base-BF16 | 61,41 GB | 97,00 % | 86,00 % | 37,00 % |
| Q8_0 | 29,48 GB | 95,00 % (-2,00 pp) | 85,00 % (-1,00 pp) | 37,00 % (+0,00 pp) |
| Q4_K_M | 21,33 GB | 93,50 % (-3,50 pp) | 83,00 % (-3,00 pp) | 34,00 % (-3,00 pp) |
| Q2_K | 16,98 GB | 92,50 % (-4,50 pp) | 80,50 % (-5,50 pp) | 31,50 % (-5,50 pp) |

Segun la model card, las diferencias en GSM8K y MATH-500 para Q4_K_M tienen intervalos de confianza al 95 % que cruzan cero, por lo que no son estadisticamente distinguibles del BF16 base a ese tamano de muestra. En ARC-MC la caida de Q4_K_M (-3,50 pp, IC [-6,40, -0,60]) si es significativa.

## Requisitos de hardware

- VRAM estimada: el tamano en disco no equivale a VRAM; el KV cache y el backend influyen. Como referencia, Q4_K_M ocupa 21,33 GB en disco y el mmproj BF16 anade espacio adicional.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alta concurrencia; RTX 4090 (24 GB) para Q4_K_M con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Cabe en consumer GPU: Q4_K_M y Q2_K en GPUs de 24 GB con `-ngl 99 -fa on`; Q8_0 (29,48 GB) requiere 32 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/Omega-Factory/Gemma-4-31B-Turbo-GGUF`), `llama-mtmd-cli` para vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-Turbo-GGUF (este) | 28,30 B (comprimido) | no disponible | apache-2.0 | GGUF + mmproj | Multimodal, compresion estructural MLP |
| google/gemma-4-31b (base) | 31,27 B | no disponible | no disponible | safetensors | Referencia BF16, sin comprimir |
| Otras cuantizaciones GGUF de Gemma 4 31B | 31,27 B | no disponible | segun autor | GGUF | Sin compresion estructural del MLP |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa adicional; la informacion proporcionada solo incluye la comparacion contra el BF16 base.

## Limitaciones y advertencias

- La compresion estructural del MLP no anade capacidades: solo reduce huella, con perdida medible en ARC-MC.
- Riesgo de alucinacion inherente al modelo base; no se documenta mitigacion especifica en esta compilacion.
- Idiomas: la model card solo declara ingles; el soporte multilingue del base no se confirma aqui.
- Longitud de contexto no documentada; validar el comportamiento en contextos largos antes de produccion.
- La licencia Apache 2.0 se declara en el repo, pero conviene verificar la licencia efectiva de google/gemma-4-31b, ya que el modelo base puede imponer terminos adicionales.
- El tamano en disco no es VRAM: hacer perfilado de memoria pico para el contexto y backend objetivo.
- Las diferencias de benchmark se midieron sobre 200 items; no extrapolar a todos los prompts.
- Repo de 69 GB: la descarga completa incluye todas las variantes; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-31B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31b
- Pagina de release y benchmarks: https://omega-factory.ai/models/gemma-4-31b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
