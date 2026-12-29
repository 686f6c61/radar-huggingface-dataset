# ProjectAfterday/PollikAI-1.1-GGUF

## Resumen

PollikAI 1.1 GGUF es la exportación en formato GGUF de PollikAI 1.1, un modelo de chat en inglés desarrollado por ProjectAfterday (entrenado desde cero por Sylbobek) y publicado bajo licencia MIT. Con 97.536.768 parámetros (aproximadamente 97,5 M) y una longitud de contexto de solo 1.024 tokens, incluye la respuesta dentro de esa ventana, lo que lo sitúa en la categoría de modelos pequeños orientados a conversación y experimentación.

El modelo es relevante por su carácter de proyecto experimental con arquitectura propia: utiliza un MLP GELU de dos proyecciones, RoPE partido por mitades y un pre-tokenizador personalizado, lo que lo aleja de la arquitectura Llama estándar. Por ello, el propio autor advierte de que requiere una compilación personalizada de llama.cpp denominada Pollik, y que la compatibilidad con llama.cpp estándar, Ollama y LM Studio no está garantizada.

El repositorio incluye cuantizaciones GGUF (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con un runner para Windows x64 (CPU con AVX2, FMA y F16C), parches de build y un fichero de verificación de la conversión. El dato de descargas y likes es 0 en el momento de la consulta, lo que indica una disponibilidad muy temprana y sin validación comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizada (Pollik): MLP GELU de dos proyecciones, RoPE split-half y pre-tokenizador propio; no compatible con la arquitectura Llama estándar |
| Parametros totales | 97.536.768 (97,5 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens, incluyendo la respuesta |
| Tipos de cuantizacion | F16, Q8_0 (por defecto), Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF; checkpoints originales en FP32 (base_model: ProjectAfterday/PollikAI-1.1) |
| Tamano del repo | 0,5 GB |
| Pipeline | text-generation |
| Variante reportada | RC5 Solo (H40) |

## Arquitectura y entrenamiento

PollikAI 1.1 es un modelo de 97,5 M de parámetros entrenado desde cero, no un ajuste de un modelo preexistente. La model card indica que emplea una arquitectura propia con tres elementos diferenciales: un MLP con activación GELU de dos proyecciones, un esquema de RoPE partido por mitades (split-half) y un pre-tokenizador personalizado. Esta combinación implica que el grafo de cómputo y la tokenización no coinciden con los de modelos de referencia como Llama o GPT, lo que obliga a usar el fork de llama.cpp parcheado incluido en el repositorio.

El entrenamiento se describe como "from scratch" y corresponde a la variante "RC5 Solo (H40)" del checkpoint base ProjectAfterday/PollikAI-1.1. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste instruccional, aunque el autor lo describes como "English chat model". La ventana de 1.024 tokens es fija e incluye tanto el prompt como la respuesta generada. El proceso de exportación GGUF se documenta con una verificación limitada: comparación del token de mayor puntuación frente al checkpoint original en FP32 para cuatro posiciones en ocho prompts cortos.

## Capacidades

- Generación de texto en inglés con formato conversacional.
- Chat interactivo mediante el runner incluido (`pollik-gguf.exe ... chat`), con comandos `/reset` y `/exit`.
- Generación a partir de un prompt único en línea de comandos.
- Conversación multi-turno dentro de la ventana de 1.024 tokens.
- Conversión de pesos a múltiples cuantizaciones GGUF con degradación medida frente a FP32.
- Soporte de ejecución en CPU Windows x64 con instrucciones AVX2, FMA y F16C.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo "thinking". Tampoco se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Experimentación con arquitecturas de transformer personalizadas: sirve para validar en local una arquitectura distinta de Llama (MLP GELU de dos proyecciones, RoPE split-half) reproduciendo el build desde fuente con el parche Pollik y comparando el comportamiento frente a transformers convencionales del mismo tamaño.
- Prototipado de chatbots de dominio acotado en inglés: con 1.024 tokens de contexto total (prompt más respuesta), encaja en asistentes de una o dos interacciones con instrucciones breves y respuestas cortas, por ejemplo, FAQ o recordatorios simples en entornos de desarrollo.
- Banco de pruebas para pipelines GGUF: al incluir cuantizaciones F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M junto a un `verification.json` con el token top-1 frente a FP32, resulta útil para medir el impacto de la cuantización en un modelo pequeño de 97,5 M.
- Ejecución en equipos sin GPU: el runner de CPU para Windows x64 con AVX2, FMA y F16C y los ficheros de 63 MB (Q4_K_M) a 196 MB (F16) permiten desplegar el modelo en máquinas de escritorio sin acelerador dedicado ni Python.
- Educación y formación técnica: por su tamaño reducido, el modelo se puede usar para ilustrar cómo se compila llama.cpp con un parche, cómo se aplica un pre-tokenizador propio y cómo se verifican conversiones de pesos entre FP32 y GGUF.
- Integración en prototipos de API compatibles con endpoints: la etiqueta `endpoints_compatible` del Hub permite exponerlo tras una API de inferencia para pruebas internas donde el requisito de latencia y tamaño de modelo es mínimo, siempre que se controle que el backend use el fork Pollik.
- Pruebas de robustez y caracterización de fallos: dado que el autor advierte explícitamente de alucinaciones, repeticiones y pérdida de contexto, el modelo sirve como caso de estudio para diseñar detectores de repetición y evaluaciones de deriva conversacional en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato cuantitativo de calidad es la verificación de conversión GGUF, que compara el token de mayor puntuación frente al checkpoint FP32 original en cuatro posiciones para ocho prompts cortos:

| Formato | Tamano (MB) | Coincidencias del token top-1 sobre 32 |
|---|---:|---:|
| F16 | 195,7 | 32 |
| Q8_0 (por defecto) | 104,3 | 30 |
| Q6_K | 80,6 | 31 |
| Q5_K_M | 71,7 | 30 |
| Q4_K_M | 63,3 | 29 |

El propio autor advierte de que esta prueba de conversión no mide la calidad global de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no se requiere GPU; el runner oficial es de CPU. En caso de usar GPU con el fork de llama.cpp, el peso del modelo es de aproximadamente 63 MB (Q4_K_M), 104 MB (Q8_0) y 196 MB (F16), por lo que el consumo de memoria dependerá del backend y del overhead de contexto, no de los pesos.
- CPU requerida: x64 con AVX2, FMA y F16C; es el requisito explícito del runner para Windows x64.
- GPU recomendadas: no disponibles; el autor solo documenta el runner de CPU. Al ser un modelo de menos de 100 M de parámetros, cualquier GPU consumer con soporte en un build de llama.cpp es sobradamente suficiente, pero no está verificada la compatibilidad con el fork Pollik en GPU.
- Encaje en GPU consumer: sí, por tamaño (por debajo de 1 GB en todos los formatos), condicionado a que el backend parcheado soporte la arquitectura.
- Opciones de despliegue: runner propio `pollik-gguf.exe` (Windows x64); compilación manual con Git, CMake 3.20+ y compilador C++17 aplicando `pollik.patch` sobre llama.cpp en el commit `0fd7adf8e96a15903f4d77e452b23c9eddfe1151`; no se garantiza compatibilidad con llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La información disponible no proporciona datos de rendimiento que permitan una comparativa cuantitativa fiable con otros modelos de ~100 M de parámetros, y la arquitectura personalizada (no compatible con llama.cpp estándar) dificulta la comparación directa de soporte. A continuación se incluye una tabla meramente estructural, sin datos de calidad:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| PollikAI 1.1 GGUF | 97,5 M | 1.024 tokens | MIT | GGUF en el Hub; requiere fork Pollik de llama.cpp |
| Alternativas de ~100 M de la misma categoria | No disponible | No disponible | No disponible | No disponible |
| Modelos de chat comparables de mayor tamano | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información suministrada modelos comparables concretos con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede alucinar, repetirse y perder el hilo de mensajes anteriores.
- Ventana de contexto muy corta: 1.024 tokens en total, incluyendo la respuesta, lo que deja un margen mínimo para diálogos de más de un par de turnos.
- Solo inglés: no hay evidencia de capacidades multilingües.
- Compatibilidad restringida: requiere la compilación Pollik de llama.cpp (parche sobre el commit `0fd7adf8e96a15903f4d77e452b23c9eddfe1151`); el funcionamiento con llama.cpp estándar, Ollama y LM Studio no está garantizado.
- Arquitectura y pre-tokenizador personalizados: las herramientas de conversión y tokenización genéricas no son aplicables, lo que complica la integración en stacks existentes.
- La verificación de las cuantizaciones es muy limitada (4 posiciones en 8 prompts cortos) y no representativa de la calidad global.
- El runner Windows incluido es un ejecutable: el propio autor recomienda revisar el código fuente o compilarlo antes de ejecutarlo.
- No hay benchmark ni evaluación independiente publicada, ni historial comunitario en el Hub (0 descargas, 0 likes en el momento de la consulta).
- La licencia MIT del proyecto cubre los pesos y el código original; existen términos de terceros separados (llama.cpp y WordNet) que deben revisarse antes del uso comercial.
- El tamaño del repo (0,5 GB) incluye el ejecutable y artefactos del entorno, no solo los GGUF.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/ProjectAfterday/PollikAI-1.1-GGUF
- Modelo base: https://huggingface.co/ProjectAfterday/PollikAI-1.1
- Repositorio de llama.cpp utilizado para el parche: https://github.com/ggml-org/llama.cpp
- Ficheros mencionados en la model card (rutas relativas al repositorio): `verification.json`, `pollik.patch`, `start.bat`, `LICENSE`, `LICENSE-llama.cpp.txt`, `WORDNET-LICENSE.txt`
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
