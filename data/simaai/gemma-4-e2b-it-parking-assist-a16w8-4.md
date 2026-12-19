# simaai/Gemma-4-E2B-it-parking-assist-a16w8-4

## Resumen

Gemma-4-E2B-it-parking-assist-a16w8-4 es un paquete compilado por simaai que combina el modelo multimodal Gemma 4 E2B-it de Google con un adaptador LoRA específico para asistencia de aparcamiento, orientado a la plataforma Modalix y al proyecto Palette IVI (interfaz de vehículo). El paquete incluye el modelo base cuantizado (activaciones BF16, pesos INT8 en prefill e INT4 en decode) junto con el adaptador `parking_assist` de rango 16 y alpha 32, entrenado solo sobre las capas de lenguaje.

Su relevancia radica en que es una opción de menor ancho de banda pensada para el Modalix DevKit de 16 GB, donde se despliega junto a Whisper small. El autor advierte explícitamente de que la calidad de respuesta y la consistencia en la interpretación de comandos son inferiores a la configuración E4B para 32 GB, y que no hay mediciones de latencia ni de memoria de pila completa disponibles todavía.

El modelo acepta entrada de imagen de 288 × 864 píxeles y tiene un límite de 4.096 tokens. No es un modelo de propósito general para inferencia estándar: está compilado con LLiMa 0.6.1 / Model SDK 3.0.0 y requiere el runtime Neat/LLiMa/PyNeat 0.6.1 y la plataforma 3.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con codificador de visión nativo y adaptador LoRA sobre capas de lenguaje |
| Parametros totales | no disponible (variante E2B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (máximo de tokens configurado) |
| Tipos de cuantizacion | Activaciones BF16; pesos INT8 en prefill e INT4 en decode; cuantización en embeddings y KV cache; visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el paquete; el modelo base Gemma 4 de Google se distribuye bajo Apache 2.0 según el NOTICE |
| Formato de pesos | Paquete compilado propietario (directorios `devkit/`, `elf_files/`, `npy_files/`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete parte del checkpoint original FP/BF16 de Gemma 4 E2B-it (no de un modelo pre-cuantizado GPTQ) y se compila con LLiMa 0.6.1 y Model SDK 3.0.0. La configuración resultante mantiene el codificador de visión nativo de Gemma 4 en BF16, mientras que la parte de lenguaje usa activaciones BF16 con pesos cuantizados a INT8 en la fase de prefill y a INT4 en la fase de decode. Los embeddings y la KV cache también están cuantizados, lo que reduce el consumo de memoria en el DevKit de 16 GB.

Sobre el modelo base se aplica un adaptador LoRA entrenado específicamente para la tarea `parking_assist`, con rango 16 y alpha 32, restringido a las capas de lenguaje. El adaptador fue entrenado para la variante E2B y el autor indica que no debe sustituirse por el adaptador de la configuración E4B. No se han publicado detalles sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados ni si hubo etapas de RLHF o DPO. La plantilla de chat utilizada en el despliegue es la generada por el compilador.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen (resolución 288 × 864).
- Interpretación de comandos para asistencia de aparcamiento, tarea principal del adaptador `parking_assist`.
- Conteo de plazas de aparcamiento a partir de imágenes, con sensibilidad al prompt según advierte el autor.
- Integración con el backend de Palette IVI para escenarios de interfaz de vehículo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Asistencia de aparcamiento en vehículo: el modelo recibe imágenes de cámara a 288 × 864 píxeles y el adaptador `parking_assist` interpreta comandos del conductor y cuenta plazas libres, integrándose en el backend de Palette IVI con el runtime Neat/LLiMa/PyNeat 0.6.1.
- Demostración de interfaz de vehículo (IVI) en el Modalix DevKit de 16 GB: el paquete está optimizado para este hardware concreto y se combina con Whisper small para la parte de reconocimiento de voz, lo que permite montar una demo completa de asistente en cabina con memoria limitada.
- Evaluación de cuantización INT8/INT4 en hardware de borde: al compilarse desde el checkpoint FP/BF16 original, sirve como referencia para medir la degradación de calidad frente a la configuración E4B en 32 GB.
- Prototipado de visión para automoción: el codificador de visión nativo en BF16 permite experimentar con tareas de percepción de escenas de aparcamiento antes de escalar a configuraciones mayores.
- Integración en pipelines de CI/CD de compilación de modelos: el script `compile.sh` permite recompilar el paquete a partir del checkpoint E2B y del adaptador fuente, lo que facilita reproducir builds en entornos automatizados.
- Base para adaptadores LoRA específicos de dominio: el paquete demuestra el flujo de aplicar un LoRA de rango 16 y alpha 32 solo sobre las capas de lenguaje de Gemma 4 E2B y compilarlo con LLiMa, patrón reutilizable para otras tareas de vehículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica además que las mediciones de memoria de pila completa y latencia para esta build no están disponibles todavía.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el paquete está pensado para el Modalix DevKit de 16 GB y el repositorio ocupa 6,8 GB.
- GPU recomendadas: Modalix DevKit de 16 GB (plataforma objetivo). No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: runtime Neat/LLiMa/PyNeat 0.6.1 sobre Platform 3.0.0, con el backend de Palette IVI apuntando al directorio del modelo y la variable `NEATRIDE_ADAPTER=parking_assist`. No se soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simaai/Gemma-4-E2B-it-parking-assist-a16w8-4 | Variante E2B (no disponible) | 4.096 tokens | Inferior al E4B en calidad y consistencia de comandos según el autor | No disponible (base Apache 2.0) | Hugging Face, 0 descargas |
| simaai/Gemma-4-E4B-it-parking-assist-a16w8-4 | Variante E4B (no disponible) | no disponible | Superior en calidad de respuesta e interpretación de comandos | No disponible | Hugging Face, para DevKit de 32 GB |
| google/gemma-4-E2B-it | Variante E2B (no disponible) | no disponible | no disponible | Apache 2.0 | Modelo base en Hugging Face |

## Limitaciones y advertencias

- Calidad de respuesta inferior y menor consistencia en la interpretación de comandos que la configuración E4B, según el propio autor.
- El conteo de plazas de aparcamiento es sensible al prompt; se recomienda evaluar con escenas conocidas.
- No se debe sustituir el adaptador E2B por el de E4B.
- El paquete solo funciona con el runtime Neat/LLiMa/PyNeat 0.6.1 y Platform 3.0.0; no es portable a stacks de inferencia estándar.
- Los directorios `devkit/`, `elf_files/` y `npy_files/` deben mantenerse juntos; no es un formato de pesos estándar.
- No hay mediciones publicadas de latencia ni de memoria de pila completa.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del adaptador.
- La licencia del paquete compilado no está indicada; la atribución Apache 2.0 del NOTICE aplica solo al modelo base de Google.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado ni idiomas declarados, lo que indica un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/simaai/Gemma-4-E2B-it-parking-assist-a16w8-4
- Configuración E4B: https://huggingface.co/simaai/Gemma-4-E4B-it-parking-assist-a16w8-4
- Modelo base: google/gemma-4-E2B-it
- Repositorio Palette IVI: https://github.com/SiMa-ai/demo-palette-ivi
- Guía de configuración del backend: https://github.com/SiMa-ai/demo-palette-ivi/blob/main/backend/README.md
