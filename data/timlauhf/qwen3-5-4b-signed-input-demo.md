# timlauHF/Qwen3.5-4B-signed-input-demo

## Resumen

Qwen3.5-4B-signed-input-demo es un experimento de investigación publicado por el usuario timlauHF que modifica el modelo Qwen3.5-4B de Alibaba para que solo responda a peticiones que lleven una firma digital Ed25519 válida. La innovación no está en el ajuste fino de los pesos de Qwen, sino en la inserción de un "circuito" de 14 capas delante de las 32 capas originales del transformer, que simula una CPU RISC-V capaz de ejecutar un verificador de firmas criptográficas dentro de los propios pesos del modelo.

El proyecto, denominado secproc, demuestra que es posible implementar lógica de control determinista (verificación criptográfica) dentro de una red neuronal, de modo que el modelo emite `<verify_failed>` y termina si la firma no es válida, o `<verify_ok>` y delega en Qwen si lo es. El autor advierte explícitamente de que las cuatro claves Ed25519 incluidas son claves de prueba públicas cuyas semillas están en el código, por lo que el mecanismo demuestra la viabilidad técnica pero no protege nada en producción.

El modelo se distribuye exclusivamente en formato GGUF y requiere parches específicos sobre llama.cpp para funcionar, además de dos ficheros que deben cargarse conjuntamente (el de Qwen y el del chip). Su relevancia es fundamentalmente investigadora: explora la frontera entre control de acceso criptográfico y modelos generativos, y ofrece una vía para auditar cómo se comportan los pesos ante entradas no firmadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (32 capas) + circuito previo de 14 capas que emula una CPU RISC-V con verificador Ed25519 |
| Parametros totales | 2.091.699.265 (según safetensors del modelo base); el repo GGUF ocupa 39,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros publicados están en BF16 y en formato compacto con matrices dispersas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (qwen.gguf + chip-stub.gguf / chip-ed25519.gguf / variantes compact) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-4B, un transformer denso de 32 capas con cabeza de salida, cuyos pesos se conservan en BF16 en el fichero `qwen.gguf` (13,9 GB). Delante de esas capas se añade un circuito de 14 capas que implementa una CPU RISC-V simulada, con firmware, tabla de claves de confianza y estado inicial embebidos en el propio fichero del chip. Cada token del prompt pasa por el chip; solo los tokens de texto llegan a las capas de Qwen, de modo que la caché de Qwen únicamente ve el texto y no el trabajo del verificador.

El verificador implementa Ed25519 según RFC 8032 mediante Monocypher. Un prompt firmado se representa como un flujo de 6,3 millones de tokens para el chip Ed25519 real, mientras que la variante stub usa una suma de comprobación de unos 4,7k tokens. El autor indica que los pesos del circuito son dispersos en un 99,95 %, y que la versión compacta recorta cada una de las 112 matrices grandes al rectángulo mínimo que contiene todos los valores no nulos, almacenando su posición en metadatos (`secproc.block.<name>`). No se documenta en la información disponible ningún proceso de RLHF, DPO ni datos de entrenamiento adicionales: se trata de una modificación de pesos (ampliación con circuito añadido), no de un ajuste fino supervisado convencional.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-4B cuando la firma es válida.
- Verificación criptográfica Ed25519 dentro de los pesos: emite `<verify_ok>` o `<verify_failed>` antes de delegar en Qwen.
- Rechazo determinista de prompts sin firma, modificados tras la firma o con tokens inesperados.
- Control de acceso a nivel de token: el host que alimenta tokens no puede elegir firmware, claves ni estado inicial.
- Integración con llama.cpp mediante parches que añaden la herramienta `llama-secproc`.
- Modo compacto que reduce el tamaño del chip de 8,5 GB a 4,2 GB manteniendo las mismas respuestas.
- No se documentan tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en seguridad de modelos: permite estudiar si un LLM puede ejecutar lógica de control determinista (verificación de firmas) sin degradar la calidad de sus respuestas, comparando con Qwen3.5-4B original mediante las 100 prompts de referencia del autor.
- Auditoría de procedencia de prompts: en un pipeline interno, cada petición se firma con una clave privada y el modelo solo procesa las que superan la verificación, lo que permite registrar qué entradas han sido aceptadas y descartar el resto.
- Demostración educativa de criptografía embebida: el fichero stub (4,2 GB, ~1 minuto) sirve para mostrar en clase o en un taller cómo un transformer puede alojar una CPU RISC-V y un verificador RFC 8032.
- Pruebas de robustez ante entradas malformadas: al rechazar cualquier token no esperado, el modelo es útil para generar conjuntos de prompts inválidos y medir el comportamiento del sistema ante ellos.
- Prototipado de control de acceso en despliegues llama.cpp: los parches permiten experimentar con `--embd-gpu` (mantener la tabla de tokens del chip en GPU, 3,55 GB extra) y `--timing` para perfilar dónde se consume el tiempo.
- Base para reconstruir el mecanismo con claves propias: el autor documenta que, sustituyendo las semillas de prueba por claves privadas reales, el mismo esquema podría usarse como filtro de entrada en entornos controlados, aunque ello requiere regenerar los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona únicamente unas "100-prompt results" para comparar las respuestas de Qwen con las del modelo modificado tras corregir un bug en el segundo parche, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el fichero `qwen.gguf` ocupa 13,9 GB en BF16 y el chip entre 4,2 GB (compacto) y 8,5 GB (completo), por lo que la carga conjunta ronda los 18-22 GB antes de caché y overhead.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para la variante compacta; para la variante completa conviene una GPU de 40 GB o más.
- En GPU de consumo: la variante `chip-ed25519-compact.gguf` + `qwen.gguf` puede caber en una RTX 4090 24 GB, aunque con poco margen; el autor indica que la verificación real tarda unos 2 minutos en una GPU.
- Despliegue: exclusivamente llama.cpp parcheado (parches `llama-secproc.patch`, `llama-secproc-m3.patch` y `llama-secproc-compact.patch` sobre el commit `3de52ac`), con el cuarto parche opcional `llama-secproc-hostopt.patch`. No se documenta compatibilidad con vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles de forma sistemática; el autor solo menciona ~1 minuto para el stub completo y ~2 minutos para la verificación Ed25519 real en una GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Verificación criptográfica embebida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-signed-input-demo | ~2,09 mil millones (según safetensors del base) | No disponible | Sí (Ed25519, RFC 8032) | Apache-2.0 | GGUF + parches llama.cpp |
| Qwen3.5-4B (base) | ~2,09 mil millones | No disponible | No | Apache-2.0 | Hugging Face, múltiples formatos |
| Modelos de 4B tipo Llama 3.2 3B / Gemma 3 4B | 3-4 mil millones | 128k (Gemma 3) / 128k (Llama 3.2) | No | Licencias comunitarias | Hugging Face, GGUF, vLLM, Ollama |

La comparativa es limitada porque no se dispone de datos de rendimiento del modelo modificado frente a su base. La diferencia principal no es de calidad generativa sino de control de acceso: ningún modelo comercial comparable incorpora verificación de firmas dentro de los pesos.

## Limitaciones y advertencias

- Las cuatro claves Ed25519 incluidas son claves de prueba públicas; sus semillas están en `secproc.protocol.TEST_SEEDS`, por lo que cualquiera puede firmar un prompt que el modelo acepte. El demo no protege nada en producción.
- El fichero stub no verifica ninguna firma: usa una suma de comprobación como sustituto, por lo que no debe confundirse con seguridad real.
- El modelo solo funciona con llama.cpp parcheado en un commit concreto (`3de52ac`); no hay soporte para vLLM, TGI u otros motores.
- La segunda versión del parche `llama-secproc-m3.patch` corrigió un bug que hacía que las respuestas de Qwen divergieran del modelo original; deben usarse los hashes SHA-256 publicados.
- La verificación Ed25519 real convierte un prompt en un flujo de 6,3 millones de tokens, con un coste de tiempo (~2 minutos en una GPU) muy superior al de una inferencia normal.
- El 99,95 % de los pesos del circuito son cero, lo que plantea dudas sobre la robustez del mecanismo ante entradas adversariales no contempladas por el autor.
- No se documentan sesgos, comportamiento multilingüe ni tasas de alucinación específicas del modelo modificado.
- La licencia Apache-2.0 se hereda de Qwen3.5-4B, pero el uso comercial del circuito y los parches requiere revisar la documentación del proyecto secproc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timlauHF/Qwen3.5-4B-signed-input-demo
- Artículo del autor: https://discounttimu.substack.com/p/make-your-llm-only-accept-signed
- Repositorio del proyecto: https://github.com/moonlightelite/secproc
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
