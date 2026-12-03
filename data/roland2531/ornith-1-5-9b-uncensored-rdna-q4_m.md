# Roland2531/Ornith-1.5-9B-uncensored-RDNA-Q4_M

## Resumen

Ornith-1.5-9B-uncensored es un modelo de lenguaje de aproximadamente 8.950 millones de parametros, derivado de la familia Qwen3.5 y distribuido por el usuario Roland2531 bajo licencia Apache-2.0. Este repositorio concreto no contiene los pesos originales en precision completa, sino tres conversiones cuantizadas en un formato propietario denominado RDNA-GGUF v3, disenado especificamente para inferencia nativa sobre GPUs AMD con arquitectura RDNA mediante HIP/ROCm. La relevancia del artefacto no reside tanto en el modelo base como en el kit de cuantizacion y el motor de inferencia asociados.

Las tres variantes publicadas (Q4_M, Q5_M-E8 y Q6-E8) ocupan entre 5,24 y 6,77 GiB, lo que permite ejecutar un modelo de casi 9.000 millones de parametros en tarjetas graficas de consumo de 8 o 16 GB, como la Radeon RX 9070. El autor reporta velocidades superiores a 106 tokens por segundo en la variante Q4_M y una degradacion de calidad medida en KLD (divergencia KL) muy contenida en las variantes de mayor precision.

El modelo base se presenta como una version "uncensored", es decir, con los mecanismos de rechazo reducidos o eliminados, y declara soporte de tool calling y capacidades conversacionales multilingues en chino, ingles y japones. Es importante senalar que se trata de una cuantizacion no oficial de la comunidad: el autor del repositorio no es el desarrollador original del modelo Ornith ni de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5); pesos en formato RDNA-GGUF v3 |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (valor configurado en el ejemplo de arranque del servidor; no se especifica el maximo nativo del modelo base) |
| Tipos de cuantizacion | Q4_M (cuerpo Q4A asimetrico g=32 + proteccion Q6I), Q5_M-E8 (Q5A + Q6I en atencion/LM-head + token_embd Q8I sin perdida), Q6-E8 (Q6I simetrico completo + token_embd Q8I sin perdida) |
| Idiomas soportados | chino (zh), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF propietario (RDNA-GGUF v3), no compatible con llama.cpp estandar |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su filiacion con Qwen3.5 y de su naturaleza densa (no MoE). El repositorio se centra en el proceso de cuantizacion, no en el entrenamiento. El cuantizador empleado, `rdna_fast_quant.py`, utiliza una transformada FWHT-512 sin calibracion y formatos Pareto con granularidad de grupo g=32, combinando cuerpos asimetricos de 4 o 5 bits con proteccion selectiva de tensores sensibles a 6 bits y embeddings en 8 bits sin perdida.

La innovacion tecnica destacable es el soporte de `--cpu-embd`, que permite descargar el tensor `token_embd` (985 MiB) a memoria RAM del host mediante copia cero, sin degradacion de velocidad ni diferencias bit a bit en la salida. Esto reduce el consumo de VRAM en aproximadamente 985 MiB y hace viable la variante Q6-E8 en GPUs de 8 GB. El motor de inferencia, RDNA-QuantKit v2.15.0, es un binario Windows x64 compilado para 13 arquitecturas RDNA distintas, con las siete DLL de runtime de ROCm 7 incluidas en el paquete. No se dispone de informacion sobre el dataset de entrenamiento, el volumen de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en chino, ingles y japones.
- Tool calling y function calling, con soporte de `llguidance` en el servidor OpenAI incluido en el kit.
- Razonamiento multi-paso orientado a agentes, segun las etiquetas del repositorio.
- Modo "uncensored": rechazo reducido ante peticiones que otros modelos alineados bloquearian.
- Reglas de decodificacion personalizables: prohibicion de frases (`ban`) y sustitucion dinamica de etiquetas TTS (`replace`).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada en entornos AMD: el servidor OpenAI incluido permite desplegar el modelo con contexto de 16.384 tokens para conversaciones multi-turno con historial extenso, sobre una unica RX 9070.
- Agentes con tool calling en produccion: la integracion de `llguidance` en el servidor permite forzar esquemas JSON validos en las llamadas a funciones, lo que facilita la orquestacion fiable de herramientas externas.
- Generacion de codigo asistida en un flujo CI/CD: el modelo puede integrarse como servicio local en un runner con GPU AMD, evitando la dependencia de APIs externas y el envio de codigo propietario a terceros.
- Procesamiento de documentos en japones y chino: el soporte nativo de estos idiomas lo hace adecuado para resumen y extraccion de informacion en corpus asiaticos sin necesidad de traduccion intermedia.
- Experimentacion con cuantizacion en hardware AMD: el repositorio sirve como caso de referencia para evaluar el impacto de formatos Q4A, Q5A y Q6I sobre la calidad, con metricas KLD publicadas.
- Generacion de contenido creativo sin filtros: la variante uncensored resulta apropiada para escritura de ficcion o guiones donde los rechazos del modelo base serian un obstaculo, siempre con revision humana posterior.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con los mecanismos de rechazo atenuados frente a su contrapartida alineada.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion relativas a una referencia sin perdida (`Q8_REF`), no benchmarks estandar de capacidades:

| Variante | Tamano | VRAM GPU estimada | Mean KLD vs Q8_REF | Median KLD vs Q8_REF | Top-5 hit |
|---|---:|---:|---:|---:|---:|
| Q4_M | 5,243 GiB | ~5,6-6,0 GiB | referencia base | referencia base | no disponible |
| Q5_M-E8 | 6,312 GiB | ~6,29 GiB | -29,1 % vs Q4_M | -66,7 % vs Q4_M | no disponible |
| Q6-E8 | 6,769 GiB | ~6,76 GiB | -51,2 % vs Q4_M | -82,9 % vs Q4_M | 20/20 |

El rendimiento de inferencia reportado es de mas de 106 tokens por segundo para Q4_M sobre una Radeon RX 9070 de 16 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 5,6 y 6,0 GiB para Q4_M, aproximadamente 6,29 GiB para Q5_M-E8 y 6,76 GiB para Q6-E8, en ambos casos con `--cpu-embd` activado.
- GPU validadas: AMD Radeon RX 9070 (gfx1201) en Windows x64; el binario incluye compilacion para 12 objetivos RDNA 2, 3, 3.5 y 4 adicionales, aunque solo la RX 9070 esta verificada en silicio real.
- Cabe en GPUs de consumo de 8 GB y 16 GB de AMD; no se documenta soporte para NVIDIA ni para GPUs integradas.
- Despliegue: motor propietario `rdna9070.exe` con servidor compatible con la API de OpenAI (`rdna_server.py`), script de arranque rapido en PowerShell y motor de embeddings en CPU puro (`rdna_embed_cpu.exe`) con AVX-512 VNNI o AVX2.
- No es compatible con llama.cpp, Ollama, vLLM ni TGI, dado que el formato de tensores es personalizado.
- Requisitos de sistema: driver AMD Adrenalin estandar y Python 3.10 o superior; las DLL de ROCm 7 van incluidas en el paquete.
- Throughput: mas de 106 tokens por segundo en Q4_M sobre RX 9070; no se publican cifras de latencia para las otras variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---:|---|---|---|---|
| Ornith-1.5-9B-uncensored RDNA-GGUF (este) | ~8,95 B | 16.384 (configurado) | RDNA-GGUF v3 | Apache-2.0 | AMD RDNA, Windows x64 |
| Qwen3.5-9B (modelo base de referencia) | ~9 B | no disponible | safetensors | no disponible | GPU genericas |
| Variantes GGUF estandar de modelos de ~9 B | ~9 B | variable | GGUF (llama.cpp) | variable | CPU, NVIDIA, AMD via Vulkan/ROCm |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y compatibilidad de despliegue.

## Limitaciones y advertencias

- Cuantizacion no oficial: el autor del repositorio no es el desarrollador del modelo base; no hay garantia de fidelidad respecto a los pesos originales mas alla de las metricas KLD reportadas.
- Formato propietario: los pesos solo funcionan con RDNA-QuantKit v2.15.0; no pueden cargarse en llama.cpp, Ollama ni otras herramientas estandar, lo que limita la portabilidad y la integracion en infraestructura existente.
- Plataforma restringida: el binario publicado es exclusivamente Windows x64; no se documenta soporte para Linux ni macOS.
- Modelo uncensored: la reduccion de rechazos implica mayor riesgo de generar contenido danino, ofensivo o legalmente problematico; requiere filtros y supervision en cualquier despliegue publico.
- Riesgo de alucinacion: inherente a los modelos de ~9 B y potencialmente agravado por la cuantizacion a 4 y 5 bits en las variantes de menor precision.
- Idiomas limitados a chino, ingles y japones; el castellano no figura entre los idiomas declarados, por lo que el rendimiento en espanol es incierto.
- La longitud de contexto de 16.384 tokens es el valor configurado en el ejemplo de arranque, no necesariamente el maximo nativo del modelo base.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo Ornith original y de Qwen3.5 antes de un uso comercial, ya que la cadena de licencias puede imponer restricciones adicionales.
- Las metricas de rendimiento proceden de una unica GPU (RX 9070) en Windows; no hay datos de escalado en otros modelos de tarjeta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Roland2531/Ornith-1.5-9B-uncensored-RDNA-Q4_M
- Motor y servidor precompilado (GitHub Release v2.15.0): https://github.com/ruina37520198-a11y/RDNA-QuantKit/releases/tag/v2.15.0
- Repositorio del kit de cuantizacion y motor: https://github.com/ruina37520198-a11y/RDNA-QuantKit
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivo de pesos Q4_M: https://huggingface.co/Roland2531/Ornith-1.5-9B-uncensored-RDNA-Q4_M/blob/main/Ornith-1.5-9B-uncensored-RDNA-Q4_M.gguf
- Archivo de pesos Q5_M-E8: https://huggingface.co/Roland2531/Ornith-1.5-9B-uncensored-RDNA-Q4_M/blob/main/Ornith-1.5-9B-uncensored-RDNA-Q5_M-E8.gguf
- Archivo de pesos Q6-E8: https://huggingface.co/Roland2531/Ornith-1.5-9B-uncensored-RDNA-Q4_M/blob/main/Ornith-1.5-9B-uncensored-RDNA-Q6-E8.gguf
