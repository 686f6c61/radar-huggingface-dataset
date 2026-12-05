# teochew-gonghang/CosyVoice3-Teochew-TTS

## Resumen

CosyVoice3-Teochew-TTS es un modelo de síntesis de voz (text-to-speech) especializado en teochew (también conocido como tiechiu o chaozhou), una variedad dialectal del min nan hablada principalmente en la región de Chaoshan, en la provincia de Guangdong (China), y por comunidades de la diáspora. Lo desarrolla el usuario teochew-gonghang y se presenta como un ajuste fino del modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512, el sistema TTS de código abierto de Alibaba/FunAudioLLM con arquitectura CosyVoice 3.

El modelo resuelve un problema de cobertura lingüística: los sistemas TTS comerciales y de código abierto rara vez incluyen variedades dialectales chinas de baja representación como el teochew, que cuenta con millones de hablantes pero escasa presencia en corpus de voz etiquetados. Al partir de un modelo preentrenado de 0,5 mil millones de parámetros y adaptarlo a este dialecto, el autor busca ofrecer síntesis de voz utilizable para aplicaciones locales y de preservación lingüística.

Es relevante por su enfoque de especialización dialectal sobre una base moderna de TTS zero-shot, y por publicarse bajo licencia CC BY 4.0, lo que facilita su reutilización. El repositorio ocupa 7,5 GB y se distribuye con pesos en safetensors y ONNX, con acceso restringido que exige aceptar condiciones en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CosyVoice 3 (modelo base FunAudioLLM/Fun-CosyVoice3-0.5B-2512) |
| Parámetros totales | 0,5 mil millones (según el modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen pesos safetensors y ONNX) |
| Idiomas soportados | chino (zh); especializado en el dialecto teochew |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de CosyVoice 3, el sistema TTS de la familia FunAudioLLM, cuyo modelo base Fun-CosyVoice3-0.5B-2512 cuenta con 0,5 mil millones de parámetros. La información disponible no detalla la composición interna de la arquitectura (módulos de tokenización de texto, modelo acústico y vocoder), ni los datos de entrenamiento empleados para el ajuste fino al teochew: número de horas de audio, composición del corpus, procedencia de las grabaciones o si se aplicaron técnicas de alineamiento o RLHF. Tampoco se documentan innovaciones técnicas específicas de esta adaptación.

La ficha del repositorio indica únicamente que se trata de un ajuste del modelo base y que se distribuye en dos formatos: safetensors para uso con la librería cosyvoice y ONNX, lo que sugiere intención de facilitar despliegue en entornos de inferencia sin dependencia del framework original. El tamaño del repositorio (7,5 GB) es coherente con un modelo de 0,5B parámetros en precisión completa junto con artefactos ONNX y posibles componentes auxiliares (vocoder, tokenizador). No se dispone de información sobre el proceso de entrenamiento ni sobre la evaluación de la calidad de la síntesis.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en teochew, orientada a la generación de audio inteligible en este dialecto.
- Integración con la librería cosyvoice, lo que permite su uso dentro del ecosistema de FunAudioLLM.
- Distribución en formato ONNX, lo que habilita inferencia en runtimes compatibles con ONNX fuera del stack Python original.
- Posible soporte de las capacidades del modelo base CosyVoice 3 (clonación de voz zero-shot, control de prosodia), si bien la información disponible no confirma que estas funciones se conserven tras el ajuste fino.
- No se documenta soporte de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo thinking; se trata de un modelo exclusivamente TTS.

## Casos de uso

- Preservación lingüística del teochew: generar audiolibros, material didáctico y grabaciones de referencia para escuelas y asociaciones de la diáspora chaozhou, donde la transmisión oral del dialecto se está debilitando.
- Atención al cliente en comercios locales de la región de Chaoshan: locuciones automáticas y respuestas de voz en teochew para sistemas de información telefónica, aprovechando que el modelo produce audio en el dialecto del cliente.
- Contenido audiovisual regional: doblaje o narración de vídeos, anuncios y podcasts dirigidos a hablantes de teochew, reduciendo la dependencia de locutores humanos para producciones de bajo presupuesto.
- Accesibilidad: lectura en voz alta de textos para personas con discapacidad visual que tengan el teochew como lengua materna, un colectivo desatendido por los TTS estándar en mandarín.
- Investigación en fonética y dialectología: generación de estímulos auditivos controlados para experimentos de percepción del habla en variedades min nan, con la ventaja de poder reproducir el mismo texto con variaciones.
- Integración en asistentes de voz locales: despliegue mediante ONNX en dispositivos o servidores de la región para dar respuestas habladas en teochew en quioscos, transporte público o servicios municipales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,5B parámetros, la inferencia en fp16 requiere del orden de 1-2 GB de VRAM para los pesos, más memoria adicional para el vocoder y los buffers de audio (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería poder ejecutar el modelo en fp16, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamaño reducido del modelo base; sin datos de latencia publicados.
- Opciones de despliegue: librería cosyvoice (formato safetensors) y runtime ONNX (formato ONNX). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CosyVoice3-Teochew-TTS | 0,5B (base) | no disponible | zh (teochew) | cc-by-4.0 | Hugging Face, acceso restringido |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 (base) | 0,5B | no disponible | zh y otros | según modelo base | Hugging Face |
| CosyVoice 2 (FunAudioLLM) | ~0,5B | no disponible | multilingüe | según versión | Hugging Face |
| Otros TTS dialectales chinos de código abierto | variable | no disponible | dialectos min, wu, etc. | variable | Hugging Face / GitHub |

La comparación cuantitativa de calidad (MOS, similitud de hablante, inteligibilidad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Documentación mínima: no se detallan datos de entrenamiento, evaluación subjetiva ni métricas de calidad, por lo que la fiabilidad del modelo en producción no está verificada.
- Cobertura limitada: solo se declara el chino como idioma, y el modelo está especializado en teochew; no se garantiza un comportamiento correcto en mandarín estándar u otras variedades.
- Riesgo de alucinación acústica: como todo TTS, puede generar pronunciaciones incorrectas, prosodia antinatural o artefactos en textos con caracteres poco frecuentes o préstamos lingüísticos.
- Sesgos: al desconocerse la composición del corpus de ajuste, no puede evaluarse el sesgo de género, edad o procedencia geográfica de las voces generadas.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base Fun-CosyVoice3-0.5B-2512, que podrían imponer restricciones adicionales.
- Estado del proyecto: con 19 descargas y 8 likes en el momento de la consulta, es un proyecto de nicho con escasa validación comunitaria; no se recomienda su uso en producción crítica sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teochew-gonghang/CosyVoice3-Teochew-TTS
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Organización FunAudioLLM en Hugging Face: https://huggingface.co/FunAudioLLM
- Repositorio CosyVoice (GitHub): https://github.com/FunAudioLLM/CosyVoice
