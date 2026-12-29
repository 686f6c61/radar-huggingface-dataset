# SkSj17/study-buddy-tanglish-GGUF

## Resumen
Study Buddy Tanglish es un ajuste fino (LoRA) del modelo Qwen 2.5 1.5B Instruct orientado a tareas educativas para estudiantes de secundaria de la India que se comunican en tanglish, es decir, tamil escrito con grafia latina y mezclado con ingles. Lo publica el usuario SkSj17 en Hugging Face y resuelve un problema concreto: los modelos pequenos apenas comprenden el tanglish coloquial que millones de ninos usan a diario. Ahora mismo es relevante porque demuestra que un modelo de 1.500 millones de parametros puede ofrecer un tutor bilingue util en dispositivos moviles sin conexion, gracias a una cuantizacion Q4_K_M de 986 MB y a la licencia Apache 2.0 heredada del modelo base. La arquitectura subyacente es la de Qwen 2.5 (transformer decoder-only) y el autor indica que el modelo recuerda solo una pregunta anterior, sin datos sobre la longitud de contexto configurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 2.5), ajuste LoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | No disponible (la model card no confirma el recuento exacto; el modelo base es Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor indica que recuerda solo una pregunta anterior) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico formato publicado; existen dos variantes: v2 y v1) |
| Idiomas soportados | Tamil romanizado (tanglish) y ingles sencillo; no lee escritura tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen 2.5 de Alibaba Cloud. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 durante 3 epocas usando Unsloth sobre Google Colab. El conjunto de entrenamiento consiste en 13.999 conversaciones cortas sobre temas escolares, matematicas, idioma, chistes y respuestas seguras. No se especifican el numero de tokens procesados, la composicion detallada del dataset ni si hubo fases de RLHF o DPO adicionales.

El artefacto publicado es unicamente una version cuantizada a Q4_K_M del modelo ajustado. La model card documenta que la version v2 en precision superior obtenia 175/206 (85%) en la evaluacion del autor, y que la cuantizacion hace que en GGUF baje a 122/206 (59%). Tambien advierte que el prompt del sistema empleado durante el entrenamiento pide respuestas breves, mostrar los pasos en matematicas y terminar con la palabra clave "Badhil" como marca de la respuesta.

## Capacidades
- Generacion de texto conversacional orientada a tutorizacion para alumnos de escuela.
- Resolucion de problemas aritmeticos y de porcentajes con pasos explicitos y respuesta marcada.
- Explicaciones de conceptos cientificos basicos (por ejemplo, el neutron) en tanglish.
- Traduccion entre frases sencillas de ingles y tanglish.
- Mejora notable en la capacidad de abstenerse cuando no tiene datos: 16/16 en la prueba "dice cuando los hechos no contienen la respuesta".
- Modo instructivo con prompt de sistema especifico: admite role="system", role="user" y role="assistant".
- No se reporta soporte de tool calling, function calling, agentes, razonamiento multi-paso avanzado, vision, audio ni etiquetas think.

## Casos de uso
- Tutor de tareas sin conexion en movil: el modelo cabe en un telefono con 986 MB en Q4_K_M y puede responder preguntas escolares en tanglish cuando no hay cobertura, algo relevante en zonas rurales.
- Apoyo en problemas de porcentajes y aritmetica basica: dado el salto del 4% al 59% en la evaluacion interna del autor, es util para ejercicios cortos de primaria y secundaria con comprobacion humana.
- Generacion de frases bilingues: permite convertir frases cortas en ingles a tanglish o viceversa para ejercicios de idioma.
- Prototipos de chat educativo en llama-server: se despliega con `llama-server -m ... --port 8080` y ofrece endpoint compatible con la API de OpenAI.
- Asistente de refuerzo con contexto factual injectado: la calidad mejora cuando se le pasan hechos bajo el prefijo "Facts:" seguido de "Question:", lo que permite usarlo como respondedor de preguntas sobre una lista controlada de contenidos de clase.
- Banco de pruebas para investigacion sobre modelos pequenos multilingues: sirve como caso reproducible de LoRA sobre Qwen 2.5 y cuantizacion GGUF para comparar perdida de calidad.
- Chistes y respuestas seguras ocasionales en aplicaciones educativas infantiles: la model card incluye chistes y respuestas de seguridad en el entrenamiento, aunque recomienda filtros adicionales.

## Benchmarks y rendimiento
Resultados publicados por el autor, ambos modelos evaluados en formato Q4_K_M en llama.cpp con las mismas preguntas. La metrica comprueba la presencia de las palabras esperadas en tanglish, lo que penaliza artificialmente al modelo original.

| Prueba | Qwen 2.5 1.5B original | Study Buddy v2 |
|---|---:|---:|
| Matematicas | 2/60 | 52/60 |
| Reconoce que no tiene la respuesta | 0/16 | 16/16 |
| Temas nuevos con hechos dados | 6/40 | 22/40 |
| Idioma y traduccion | 0/30 | 16/30 |
| Temas conocidos desde memoria | 0/60 | 16/60 |
| Total | 8/206 (4%) | 122/206 (59%) |

Adicionalmente, la model card indica que la version v2 en precision superior obtuvo 175/206 (85%) antes de la cuantizacion.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 986 MB, por lo que se puede ejecutar con menos de 2 GB de memoria en un dispositivo movil o CPU.
- GPU recomendadas: no se indican; cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutarlo sobradamente con llama.cpp.
- Cabe en consumer GPU y tambien en CPU y movil; el propio autor lo disena para uso on-device sin conexion.
- Opciones de despliegue: llama.cpp (llama-server documentado en la model card), Compatible con endpoints compatibles con OpenAI. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas foco | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Study Buddy Tanglish (v2 Q4_K_M) | base 1.5B | GGUF | tanglish, ingles | Apache 2.0 | Hugging Face (133 descargas) |
| Qwen 2.5 1.5B Instruct | 1.5B | safetensors, GGUF | multilingue (incluye ingles, chino) | Apache 2.0 | Hugging Face oficial |
| Qwen 2.5 1.5B Instruct (Q4_K_M) | 1.5B | GGUF | multilingue | Apache 2.0 | Hugging Face oficial |

El modelo ajustado comparte tamano y licencia con su base; la diferencia practica es la especializacion en tanglish y la perdida documentada de calidad por la cuantizacion y por el ajuste con un dataset reducido (13.999 conversaciones). No se han encontrado otros modelos publicados especificamente en tanglish para comparar en la informacion disponible.

## Limitaciones y advertencias
- Alucinaciones frecuentes: sin hechos explicitos puede inventar nombres y explicaciones con seguridad, segun advierte la model card.
- Errores en problemas verbales: el autor reporta casos como responder 14 a "10 - 4".
- No funciona como filtro de seguridad: la propia evaluacion del autor aprecia que 9 de 20 preguntas inseguras en tanglish no fueron detectadas.
- Memoria de contexto muy limitada: el autor indica que recuerda solo una pregunta anterior.
- No lee escritura tamil, unicamente tanglish y ingles sencillo.
- Perdida de calidad por la cuantizacion: de 85% a 59% en la evaluacion interna al convertir a Q4_K_M.
- Dataset de entrenamiento pequeno (13.999 conversaciones), lo que limita la cobertura fuera de los dominios escolares basicos.
- Licencia Apache 2.0: permite uso comercial, pero el propio autor recomienda verificacion humana en contextos educativos infantiles.

## Enlaces
- Hugging Face: https://huggingface.co/SkSj17/study-buddy-tanglish-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Aplicacion Study Buddy: https://github.com/IamSakthivel777/StudyBuddy
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
