# OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF

## Resumen

OpenInline Go FIM 7B GGUF es la distribución cuantizada en formato GGUF de un ajuste fino (LoRA ya fusionado) sobre Qwen2.5-Coder-7B, especializado en autocompletado de código Go en modo fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto orientado a completado inline local para editores como VS Code, y se publica bajo licencia Apache 2.0. El modelo predice una inserción corta de Go a partir del texto que rodea al cursor, usando las etiquetas FIM estándar (`fim_prefix`, `fim_suffix`, `fim_middle`).

La relevancia práctica está en que permite autocompletado de código sin salir de la máquina ni depender de servicios en la nube: el repositorio ofrece dos pesos GGUF (Q4_K_M de 4,68 GB y Q8_0 de 8,10 GB) que se ejecutan con llama.cpp o llama-server y se conectan al endpoint `/v1` de la extensión OpenInline. El modelo base tiene 7.615.616.512 parámetros (unos 7,6 B) y se distribuye con la versión v0.3.0.

Conviene señalar que el ajuste está optimizado para inserciones breves en Go, no para generación general: la propia documentación advierte de que el adaptador v0.3.0 "adivinó" en las 72 pruebas de información ausente, por lo que las sugerencias deben verificarse contra el código circundante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-7B; detalles internos no disponibles) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB) y Q8_0 (8,10 GB); también existen BF16, MLX-8bit y MLX-4bit en repositorios hermanos |
| Idiomas soportados | No disponibles (especializado en código Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`OpenInline-Go-7B-FIM-Q4_K_M.gguf`, `OpenInline-Go-7B-FIM-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B, un transformer decoder-only de unos 7,6 B de parámetros, sobre el que se ha aplicado un ajuste fino tipo LoRA especializado en fill-in-the-middle para Go. El adaptador está fusionado en los pesos publicados, de modo que los GGUF son autocontenidos y no requieren cargar el LoRA por separado. El prompt esperado usa las etiquetas FIM (`fim_prefix`, `fim_suffix`, `fim_middle`) y el modelo devuelve la inserción correspondiente al hueco del cursor.

Los datasets de entrenamiento declarados en la model card son `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`. No se han publicado datos sobre número de tokens, composición exacta del dataset, ni sobre si hubo etapas de RLHF o DPO. La documentación menciona una versión v0.3.0 y compara resultados frente a v0.2.0 y frente al modelo base sin adaptar, con evaluaciones en llama.cpp (600 prompts de desarrollo, decodificación greedy, límite de 128 tokens) y en MLX 8-bit (2.096 casos de Go puntuados).

## Capacidades

- Autocompletado de código Go en modo fill-in-the-middle a partir del contexto anterior y posterior al cursor.
- Predicción de inserciones cortas (identificadores, operandos, condiciones, expresiones) en huecos de código.
- Sugerencias de edición puntuales sobre código existente (la métrica "Edits" evalúa cambios sobre fragmentos).
- Integración con la extensión OpenInline para VS Code mediante servidor local llama-server en el endpoint `/v1` con plantilla `qwen`.
- Funcionamiento completamente local y offline (ejemplo oficial con `--offline --no-conversation`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta al servidor llama-server local y sugiere inserciones en archivos Go según el contexto del cursor, manteniendo el código en la máquina sin servicios en la nube.
- Asistencia en funciones Go incompletas: dado un esqueleto con un hueco (por ejemplo, tras `return a +`), el modelo propone la expresión que falta (en el ejemplo oficial, `' b'`), útil para completar firmas, condiciones y operandos.
- Edición asistida de código existente: la métrica de "Edits" indica que el modelo puede proponer cambios puntuales sobre fragmentos ya escritos, aplicable a refactorizaciones pequeñas supervisadas por el desarrollador.
- Entornos con requisitos de privacidad: al ejecutarse con llama.cpp de forma offline, encaja en equipos donde el código no puede salir de la red corporativa.
- Prototipado y formación: desarrolladores que aprenden Go pueden recibir sugerencias locales con modelos de 4,68 GB (Q4_K_M) en portátiles con recursos moderados.
- Integración en pipelines de revisión: como generador de inserciones verificables, puede alimentar comprobaciones automáticas que validen que la sugerencia compila antes de aplicarla (la documentación recomienda verificar identificadores, operandos y condiciones).

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye evaluaciones propias del proyecto:

**Comparativa de builds GGUF v0.2.0 vs v0.3.0** (600 prompts de desarrollo, greedy, 128 tokens):

| Check | Q8_0 v0.2.0 | Q8_0 v0.3.0 | Cambio | Q4_K_M v0.2.0 | Q4_K_M v0.3.0 | Cambio |
|---|---:|---:|---:|---:|---:|---:|
| Natural gaps | 89/200 | 93/200 | +4 | 95/200 | 93/200 | −2 |
| Identifiers | 84/96 | 88/96 | +4 | 86/96 | 86/96 | 0 |
| Edits | 30/42 | 28/42 | −2 | 28/42 | 27/42 | −1 |
| Supported facts | 53/144 | 52/144 | −1 | 54/144 | 50/144 | −4 |
| Unwanted offers (menor es mejor) | 0/21 | 1/21 | +1 | 0/21 | 1/21 | +1 |

En las 507 peticiones soportadas, Q4_K_M recuperó 280 inserciones exactas frente a 288 de v0.2.0 y 270 del base 4-bit sin adaptar. En las 144 peticiones con evidencia, el base sin adaptar obtuvo 64 frente a 50 de este build.

**OpenInline Quality Score (OQS) en MLX 8-bit** (2.096 casos de Go; OQS-250 exige decisión correcta en menos de 250 ms):

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 55.6 | 33.9 |
| Go v0.2.0 | 57.7 | 37.6 |
| Go v0.3.0 | 57.8 | 36.9 |

La propia documentación concluye que no hay un ganador claro entre v0.2.0 y v0.3.0: v0.3.0 gana 0,09 puntos OQS y pierde 0,70 en OQS-250, con intervalos de confianza del 95 % que incluyen cero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M (4,68 GB de pesos más overhead de contexto y runtime) y 9-10 GB con Q8_0 (8,10 GB de pesos más overhead).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y 10-12 GB para Q8_0; en servidores, A100 o H100 con holgura sobrada.
- Cabe en GPU de consumo: sí, Q4_K_M en tarjetas de 8 GB o más y Q8_0 en tarjetas de 12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-server`), extensión OpenInline para VS Code conectada al endpoint `/v1` con plantilla `qwen`; también hay builds MLX-8bit y MLX-4bit para Apple Silicon.
- Latencia y throughput: no se publican cifras absolutas; la métrica OQS-250 evalúa la proporción de decisiones completadas en menos de 250 ms (36,9-37,6 sobre 100 para las versiones Go en MLX 8-bit).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 7B GGUF | ~7,6 B | No disponible | FIM en Go (ajuste LoRA fusionado) | Apache 2.0 | GGUF Q4_K_M/Q8_0 en Hugging Face |
| Qwen2.5-Coder-7B (base) | ~7,6 B | No disponible en esta ficha | Código general multilingüe | Apache 2.0 (según proyecto Qwen) | Múltiples formatos en Hugging Face |
| OpenInline Go FIM 7B BF16/MLX | ~7,6 B | No disponible | Igual que este, en otros formatos | Apache 2.0 | Repositorios hermanos (BF16, MLX-8bit, MLX-4bit) |

En la evaluación OQS del proyecto, el modelo base Qwen2.5-Coder obtiene 55,6 frente a 57,8 de la versión Go v0.3.0; en las 144 peticiones con evidencia, el base sin adaptar puntúa mejor (64 frente a 50), por lo que el ajuste no mejora uniformemente al base.

## Limitaciones y advertencias

- El adaptador v0.3.0 "adivinó" en las 72 pruebas de información ausente: no debe confiarse en sugerencias cuando falte contexto, y hay que verificar identificadores, operandos y condiciones contra el código circundante.
- Una sugerencia puede cambiar el comportamiento del programa aunque compile correctamente.
- Q4_K_M pierde precisión frente a Q8_0: en la comparativa con v0.2.0 perdió dos coincidencias naturales y cuatro hechos soportados; se recomienda Q8_0 si la memoria lo permite.
- Ambos builds nuevos (v0.3.0) generaron más "ofertas no deseadas" (sugerencias sobre código completo) que v0.2.0: 1/21 frente a 0/21.
- El modelo está especializado en Go y en inserciones cortas; no se documentan capacidades multilingües ni de conversación general.
- No hay datos publicados sobre sesgos, alucinación en sentido amplio ni longitud de contexto soportada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-Coder en su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-GGUF/blob/main/SHA256SUMS
- Modelo base (BF16): https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-BF16/tree/v0.3.0
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-LoRA/tree/v0.3.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-8bit/tree/v0.3.0
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Go-FIM-MLX-4bit/tree/v0.3.0
- Documentación: https://docs.openinline.dev/
- Guía de proveedor llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Primeros pasos: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Documento de evaluación OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
