# tinytrashlabs/supertonic-3-voice-encoder

## Resumen

SuperTonic 3 Voice Encoder (MLX) es un codificador de voz derivado de `open-supertonic2-pytorch` de Flávio De Melo, convertido a formato safetensors para su uso con el framework MLX de Apple. Su función es transformar audio de voz en latentes compatibles con el sistema SuperTonic, lo que permite crear voces personalizadas (voice cloning) a partir de grabaciones. No es un modelo de texto a voz completo: es una pieza auxiliar del pipeline de clonación de voz.

El modelo lo publica `tinytrashlabs` como componente de Gloam Voice Studio, una aplicación de escritorio gratuita y de código abierto para macOS que descarga el codificador la primera vez que el usuario crea una voz SuperTonic 3. La conversión mantiene una fidelidad numérica alta (error absoluto medio de 4,4e-6 frente al modelo original) y añade una pequeña regresión para reconstruir la banda por encima de 12 o 16 kHz en grabaciones de 24 y 32 kHz.

Su relevancia es acotada pero específica: facilita el clonado de voz en local sobre hardware Apple Silicon sin depender de servicios en la nube, aunque con las restricciones de licencia OpenRAIL-M y las advertencias del autor sobre posibles términos no comerciales en los datos de entrenamiento originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz (speech encoder) para latentes SuperTonic; detalles internos no disponibles |
| Parametros totales | No disponible (tamano del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors para MLX) |
| Idiomas soportados | No disponibles |
| Licencia | BigScience Open RAIL-M (openrail) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del codificador: se describe únicamente como un componente que convierte voz en latentes compatible con SuperTonic. El modelo original (`open-supertonic2-pytorch`) se entrenó para SuperTonic 2, y aquí se reutiliza con SuperTonic 3 para el ajuste de voces. La conversión a MLX se realizó desde PyTorch a safetensors, con una verificación de equivalencia numérica de 4,4e-6 de error absoluto medio.

Como innovación añadida en la conversión, se incorporó una regresión ligera que reconstruye la banda superior a 12 o 16 kHz en grabaciones de 24 y 32 kHz, necesaria para el funcionamiento del codificador. Esta regresión se entrenó con líneas habladas por las voces predefinidas de SuperTonic 3. No se dispone de información sobre volumen de datos, composición del dataset, ni métodos de ajuste como RLHF o DPO.

## Capacidades

- Codificación de voz a latentes SuperTonic para crear voces personalizadas (voice cloning) a partir de grabaciones.
- Integración con el pipeline de SuperTonic 3 para el ajuste de voces.
- Reconstrucción de la banda de alta frecuencia (12/16 kHz) en grabaciones de 24 y 32 kHz.
- Ejecución local sobre Apple Silicon mediante MLX.
- No es un modelo generativo de texto a voz por sí mismo; no produce audio directamente.
- Soporte de tool calling, agentes, razonamiento o visión: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Creación de voces personalizadas en Gloam Voice Studio: la aplicación descarga este codificador la primera vez que el usuario crea una voz SuperTonic 3 a partir de una grabación y lo usa para extraer latentes.
- Clonado de voz en local sobre macOS: al ejecutarse con MLX en Apple Silicon, permite procesar grabaciones sin subir audio a servicios externos.
- Prototipado de pipelines de voz en investigación: el codificador ofrece una interfaz MLX para convertir audio en latentes y experimentar con el espacio latente de SuperTonic.
- Producción de contenido accesible con voces propias: creadores que graban su propia voz pueden generar un perfil reutilizable en el ecosistema SuperTonic sin costes de API.
- Integración en herramientas de terceros sobre SuperTonic 3: al ser un safetensors estándar con licencia OpenRAIL-M, puede incorporarse en flujos que necesiten construir voces nuevas a partir de audio.
- Reconstrucción de grabaciones de 24/32 kHz: la regresión añadida permite procesar material grabado a esas frecuencias manteniendo la banda alta necesaria para el codificador.

Cada uno de estos casos asume el consentimiento explícito de la persona cuya voz se clona, tal como exige la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de fidelidad publicado es el error absoluto medio de conversión respecto al modelo PyTorch original: 4,4e-6.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere un modelo pequeño que debería caber con holgura en memoria unificada de Apple Silicon.
- GPU recomendadas: el modelo usa MLX, orientado a chips de Apple (M1 y posteriores); no consta soporte oficial para GPU CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; está pensado para Mac con Apple Silicon.
- Opciones de despliegue: MLX (librería declarada), a través de Gloam Voice Studio o de scripts propios; no consta soporte de vLLM, Ollama, llama.cpp o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Funcion | Licencia | Disponibilidad |
|---|---|---|---|
| tinytrashlabs/supertonic-3-voice-encoder | Codificador de voz a latentes para SuperTonic 3 (MLX) | OpenRAIL-M | Hugging Face, 0 descargas al momento de la ficha |
| fdemelo/open-supertonic2-pytorch | Modelo original en PyTorch del que deriva | No disponible | Hugging Face |
| Codificadores de voz de otros sistemas TTS | Funcion equivalente en otros ecosistemas | Variable | No disponible como comparativa concreta |

No se dispone de datos de rendimiento ni de otros codificadores de voz directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial, no afiliada ni respaldada por Supertone ni por su autor.
- Licencia BigScience Open RAIL-M: las restricciones de uso se aplican al usuario y deben transmitirse con cualquier copia o derivado.
- El autor advierte de que algunas grabaciones de entrenamiento tienen términos no comerciales y no está resuelto si esos términos alcanzan a los pesos; hay que verificarlo antes de un uso comercial.
- Solo debe clonarse la voz de personas que hayan dado su consentimiento.
- El modelo original se diseñó para SuperTonic 2; su uso con SuperTonic 3 funciona para el ajuste de voces, pero no está validado formalmente.
- No se especifican idiomas soportados; el comportamiento fuera de los idiomas de entrenamiento es desconocido.
- Riesgo de alucinación: no aplica en sentido estricto, pero la calidad del clonado dependerá de la calidad de la grabación y de la regresión añadida.
- La falta de benchmarks y de documentación de arquitectura limita la evaluación rigurosa para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinytrashlabs/supertonic-3-voice-encoder
- Modelo base: https://huggingface.co/fdemelo/open-supertonic2-pytorch
- Código del modelo original: https://github.com/femelo/open-supertonic-tts
- Aplicación Gloam Voice Studio: https://github.com/TinyTrashLabs/gloam-voice-studio
