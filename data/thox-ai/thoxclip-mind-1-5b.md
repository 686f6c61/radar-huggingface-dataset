# Thox-ai/ThoxClip-Mind-1.5B

## Resumen

ThoxClip-Mind-1.5B es un paquete de configuración publicado por Thox-ai sobre los pesos de Qwen/Qwen2.5-1.5B-Instruct, orientado a inferencia local y a soporte de decisiones en dispositivo. El repositorio no contiene pesos entrenados propios: incluye un `Modelfile` de Ollama, un `manifest.json` con las versiones fijadas y un paquete de conocimiento (`thox-knowledge-v0.1.jsonl`) con 8 entradas públicas verificadas. El autor indica explícitamente que no ha entrenado los pesos.

El modelo se distribuye como build de Ollama (`Thox-ai/thoxclip-mind-1.5b`, 0,99 GB en la etiqueta por defecto) y puede reconstruirse localmente a partir del repositorio. La configuración está fijada al digest `65ec0654…` de la etiqueta `qwen2.5:1.5b`. El autor ha marcado esta ficha como copia retirada: recomienda usar Thox-ai/ThoxIOS-Edge-1.5B, con pesos idénticos.

Su relevancia es acotada: sirve como ejemplo de empaquetado reproducible (perfil de sistema, conocimiento versionado, pines de digest) para despliegues offline en entornos con 1,5B parámetros de presupuesto y unos 1,4 GB de RAM. El autor advierte de que la configuración no está cualificada en hardware de dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; sin entrenamiento ni modificación de arquitectura por Thox) |
| Parámetros totales | 1,5B |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la evaluación publicada; no se declara límite propio distinto del modelo base |
| Tipos de cuantización | Q4 clase (build de Ollama de 0,99 GB; la model card habla de "1.5B Q4-class model"); no se enumeran otras cuantizaciones |
| Idiomas soportados | Inglés (campo `language: en`) |
| Licencia | Apache-2.0, heredada del modelo base. Elementos propios de Thox: perfil de sistema, knowledge pack y empaquetado |
| Formato de pesos | Ninguno propio en el repositorio; se usa `Modelfile` de Ollama que descarga la capa base fijada por digest |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros. Thox no realizó entrenamiento, ajuste fino ni fusión de pesos: la personalización consiste en un perfil de sistema incluido en el `Modelfile` y en un paquete de conocimiento v0.1 (8 entradas públicas verificadas en JSONL) pensado para respuestas con fundamento por recuperación.

El repositorio almacena únicamente tres archivos: `Modelfile` (451 B), `manifest.json` (387 B) y `thox-knowledge-v0.1.jsonl` (4652 B). El build de Ollama reutiliza la capa base fijada al digest SHA-256 `65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b` (`qwen2.5:1.5b`) más una capa de perfil. No hay datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO) propias, porque no se ha entrenado.

## Capacidades

- Generación de texto en inglés mediante `text-generation`, con respuestas cortas y de formato largo.
- Soporte de respuestas fundamentadas con pasajes suministrados: el paquete de conocimiento v0.1 se usa para recuperación y el perfil de sistema exige no inventar especificaciones de Thox sin contexto.
- Declinación ante trampas de topología fabricada: el autor reporta que el modelo rechaza confirmar topologías inexistentes.
- Respuestas de enrutamiento etiquetadas como recomendación (local primero, nube solo con consentimiento explícito), no como estado en vivo.
- Inclusión de etiquetas think en la familia base; la model card no documenta un modo de razonamiento específico para este empaquetado.
- No se declara soporte de tool calling, function calling, agentes multilongitud, visión, audio ni razonamiento multi-paso avanzado.
- Ejecución standalone y offline a través del endpoint local de Ollama.

## Casos de uso

- Asistente local de consulta documental: con el knowledge pack v0.1 y pasajes recuperados, el modelo responde preguntas factuales sobre la documentación incluida sin salir de la máquina.
- Punto de entrada de soporte de decisiones en dispositivo: el autor declara el propósito "on-device decision support" para la configuración ThoxClip; encaja en consultas acotadas con 8.192 tokens de contexto.
- Generación de borradores y resúmenes cortos en texto: flujos de redacción en inglés donde una tasa de 20,87 tok/s en CPU y 1,37 GB de RAM son suficientes.
- Prototipado y pruebas de despliegue reproducible: el `manifest.json` y el `Modelfile` permiten reproducir bit a bit la configuración base para validar pipelines de publicación.
- Evaluación de requisitos de grounding: la métrica de 7/8 temas respondidos con los hechos del paquete facilita validar plantillas de recuperación antes de cambiar a un modelo mayor.
- Demo de despliegue offline en entornos sin red: todo el tráfico de inferencia permanece en local, sin dependencia de API externa.
- Integración opcional con el runtime de Thox (descubrimiento MeshStack y ejecución autorizada) cuando se requiere coordinación entre dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. Los únicos datos del autor son mediciones internas del 31-10-2026:

| Métrica | Resultado | Condición |
|---|---|---|
| Generación long-form | 20,87 tok/s | 1.024 tokens, CPU x86_64 (4 vCPU / 8 GB) |
| Respuestas cortas | 21,5–30,7 tok/s | set de smoke tests |
| Memoria en carga | 1,37 GB RAM / 0 GB VRAM | ejecución en CPU |
| Smoke tests factoriales | 3/3 coherentes | preguntas de fábrica |
| Grounding del knowledge pack v0.1 | 7/8 temas | un pasaje por pregunta |
| Trampa de topología fabricada | declinada | no confirmó topología inexistente |
| Enrutamiento | recomendación etiquetada | no afirmó estado en vivo |

## Requisitos de hardware

- VRAM estimada: 0 GB en el build Q4 medido en CPU; para ejecución en GPU se necesitan aproximadamente 1,2–1,8 GB según contexto y overhead.
- Memoria RAM: 1,37 GB con el modelo cargado a 8.192 tokens de contexto en la medición del autor.
- GPUs recomendadas: el autor no indica GPU específicas. Por tamaño, funciona en hardware de portátil y en GPUs de consumo; la documentación solo certifica el entorno CPU x86_64 de 4 vCPU / 8 GB.
- Encaje en GPU de consumo: sí, en cualquier GPU con ≥ 2 GB de VRAM; no hay medidas publicadas en GPU.
- Despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thoxclip-mind-1.5b` o construcción local con `ollama create`). No se documentan despliegues con vLLM, llama.cpp, TGI ni formatos GGUF/safetensors propios.
- Latencia y throughput: 20,87 tok/s en generación long-form y 21,5–30,7 tok/s en respuestas cortas, ambos medidos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxClip-Mind-1.5B | 1,5B | 8.192 tokens (evaluado) | 20,87 tok/s long-form en CPU; sin benchmarks | Apache-2.0 | Ollama + Hugging Face (copia retirada) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | No disponible | Apache-2.0 | Hugging Face |
| Thox-ai/ThoxIOS-Edge-1.5B | 1,5B | No disponible | No disponible | Apache-2.0 | Ollama + Hugging Face (recomendado por el autor) |

Frente al modelo base, la diferencia es de empaquetado: perfil de sistema, knowledge pack v0.1 y pines de digest, sin cambios en los pesos. Frente a ThoxIOS-Edge-1.5B no hay diferencia técnica declarada; el propio autor indica que son los mismos pesos y que esta ficha solo se mantiene para no romper enlaces.

## Limitaciones y advertencias

- Copia retirada: el autor desaconseja su uso y remite a Thox-ai/ThoxIOS-Edge-1.5B; este repositorio no recibirá actualizaciones.
- Sin entrenamiento propio: cualquier capacidad y comportamiento proviene de Qwen2.5-1.5B-Instruct, moderado por un perfil de sistema de 451 B.
- Razón y memoria limitadas por el tamaño: con 1,5B parámetros se esperan errores de razonamiento y recuerdo; el grounding medido es 7/8, no 8/8.
- Sesgos y alucinaciones: son los del modelo base; la única mitigación es el perfil de sistema y el paquete de conocimiento. Sin contexto suministrado, el modelo debería declinar afirmar especificaciones de Thox.
- Idioma: solo inglés; el español no está declarado como soportado.
- Licencia: Apache-2.0 heredada del base, con elementos propios de Thox (perfil, knowledge pack, empaquetado) bajo su titularidad. No se documentan restricciones comerciales adicionales.
- Estado de cualificación: la configuración no está cualificada en hardware de dispositivo; el autor lo advierte expresamente pese al nombre comercial "ThoxClip (12 GB)".
- Acciones externas: requieren autorización del runtime; los pesos por sí solos no ofrecen enrutamiento ni acceso a malla.
- Repositorio: tamaño de 0,0 GB, sin pesos descargables directamente; requiere Ollama o descarga previa del base.
- Metadatos: 0 descargas y 0 likes en el momento de la consulta; versión última actualizada el 13-12-2026.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Mind-1.5B
- Repositorio sustituto recomendado: https://huggingface.co/Thox-ai/ThoxIOS-Edge-1.5B
- Ollama (modelo sustituto): https://ollama.com/thox-ai/thox-ios-edge-1.5b
- Ollama (build de esta ficha): https://ollama.com/Thox-ai/thoxclip-mind-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
