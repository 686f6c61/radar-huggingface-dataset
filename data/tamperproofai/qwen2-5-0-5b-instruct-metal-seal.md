# tamperproofai/Qwen2.5-0.5B-Instruct-metal-seal

## Resumen

Qwen2.5-0.5B-Instruct-metal-seal es un empaquetado "SEAL" del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario tamperproofai en Hugging Face. No se trata de un modelo entrenado desde cero: es una conversión del checkpoint original de Qwen a un formato propietario de pesos cifrados y "a prueba de manipulaciones" (tamperproof), orientado a su ejecución con el motor nativo `libseal` en hardware Apple Silicon.

El paquete ocupa 314,21 MiB con cuantización q4p y mantiene las capacidades conversacionales de un modelo de 0,5B parámetros y ~32.000 tokens de contexto (datos del modelo base Qwen2.5). Su relevancia radica en el mecanismo de integridad: el autor distribuye un único archivo SEAL con SHA-256 verificable que el motor carga directamente sin los formatos convencionales (safetensors, GGUF).

Es un artefacto experimental con 0 descargas y 0 likes en el momento de la ficha; cualquier uso en producción debe evaluarse con cautela por la falta de documentación, benchmarks y soporte comunitario.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha SEAL; el modelo base Qwen2.5-0.5B-Instruct soporta 32.000 tokens (dato externo) |
| Tipos de cuantizacion | q4p (cuantización 4 bits propietaria del formato SEAL) |
| Idiomas soportados | no disponible en la ficha; Qwen2.5 cubre ~29 idiomas (dato externo) |
| Licencia | apache-2.0 |
| Formato de pesos | SEAL (pesos cifrados, `libseal`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto no contiene información sobre entrenamiento propio: es un empaquetado del Qwen2.5-0.5B-Instruct original, desarrollado por Alibaba, que emplea una arquitectura transformer decoder-only con 0,5B parámetros y ventana de 32.000 tokens en su versión oficial. La conversión a SEAL se limita a transformar y cifrar los pesos, no a reentrenarlos ni a aplicar ajustes posteriores.

El componente técnico distintivo es el formato SEAL: un paquete "fused" con cuantización q4p pensado para ejecutarse mediante `libseal` en Apple Silicon, con caché KV en proceso y carga en frío de ~2,1 s en un M4, logrando ~2,9 tokens/s. Esta tasa es notablemente baja para un modelo de 0,5B, lo que sugiere que la sobrecarga del motor y del cifrado domina el coste de inferencia.

## Capacidades

- Generación de texto conversacional en modo instruct (heredada de Qwen2.5-0.5B-Instruct).
- Razonamiento básico y respuesta a instrucciones de complejidad baja a media.
- Generación de código sencillo y tareas matemáticas elementales.
- Instrucciones multi-turno y seguimiento de contexto hasta la ventana del modelo base.
- Capacidades multilingües parciales (las del modelo base Qwen2.5).
- No se documentan tool calling, function calling, agentes ni modos de razonamiento explícito.
- Verificación de integridad mediante SHA-256 del fichero SEAL.

## Casos de uso

- Verificación de integridad en despliegues locales: el paquete incluye hash SHA-256, y `seal serve` permite levantar un servidor HTTP verificable que puede validarse antes de servir peticiones en un entorno controlado.
- Prototipado de asistentes de chat ligeros en Apple Silicon: la carga rápida (~2,1 s en M4) facilita pruebas iterativas sin GPU dedicada.
- Educación y demostraciones de seguridad de modelos: el formato SEAL sirve como ejemplo de distribución con pesos cifrados y "tamperproof" para estudiar mecanismos de integridad.
- Chat asistencial de baja complejidad en prototipos internos: respuestas a instrucciones cortas en aplicaciones de copiloto personal, siempre que no se requiera baja latencia.
- Pruebas de integración con `opencode` y clientes locales: los tags `opencode` y `ollama` sugieren flujos de desarrollo con herramientas emergentes que consumen modelos locales.
- Experimentación docente sobre cuantización q4p y motores nativos en arquitecturas Apple: comparar rendimiento y calidad frente a formatos estándar (GGUF, safetensors).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es operativa: ~2,9 tokens/s en Apple M4 y carga en frío de ~2,1 s usando `libseal`.

## Requisitos de hardware

- RAM/VRAM estimada: el fichero SEAL ocupa 314,21 MiB; en ejecución, el footprint de un 0,5B en q4 suele situarse en menos de 1 GB (valor no publicado por el autor).
- GPU recomendadas: Apple Silicon (el autor cita Apple M4 como referencia); no se especifican unidades CUDA.
- Consumer GPU: no se documenta compatibilidad con RTX 4090, RTX 3090 ni similares; el motor nativo está orientado a Apple Silicon.
- Despliegue: `seal serve --seal-file hf://tamperproofai/Qwen2.5-0.5B-Instruct-metal-seal --port 8080`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia/throughput: ~2,9 tokens/s en M4; no se aportan datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.000 tokens | Apache 2.0 | safetensors, GGUF | Amplia (Qwen) |
| Qwen2.5-0.5B-Instruct-metal-seal | 0,5B | no disponible en SEAL | Apache 2.0 | SEAL cifrado | 0 descargas |
| Llama 3.2 1B Instruct | 1,2B | 128k tokens | Llama 3.2 Community | safetensors, GGUF | Amplia (Meta) |
| SmolLM2-360M-Instruct | 0,36B | 8k tokens | Apache 2.0 | safetensors, GGUF | Amplia (Hugging Face) |

## Limitaciones y advertencias

- Hereda los sesgos y riesgos de alucinación del Qwen2.5-0.5B-Instruct, agravados por su tamaño reducido.
- El formato SEAL no es estándar: ejecutar el modelo requiere el motor `libseal`, no interoperable con ecosistemas comunes (llama.cpp, vLLM, Ollama).
- Rendimiento de ~2,9 tok/s, muy bajo para uso interactivo en producción.
- No se documentan idiomas soportados ni longitud de contexto en la ficha SEAL.
- La licencia es Apache 2.0 (heredada del base), pero la naturaleza cifrada de los pesos puede impedir auditorías del contenido del artefacto.
- Cero descargas y cero likes: ausencia total de validación comunitaria; tratar como experimento sin garantías de mantenimiento.
- No hay documentación sobre verificación reproducible del SHA-256 ni de qué componente concreto cifra el paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamperproofai/Qwen2.5-0.5B-Instruct-metal-seal
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de Qwen2.5 (referencia): no disponible en la información proporcionada
- Documentación de `libseal` / `seal serve`: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
