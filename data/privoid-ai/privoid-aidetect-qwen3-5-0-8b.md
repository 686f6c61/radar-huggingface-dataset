# Privoid-ai/Privoid-AIDetect-Qwen3.5-0.8B

## Resumen
Privoid-AIDetect-Qwen3.5-0.8B es un modelo de clasificacion de texto desarrollado por Privoid-ai que estima la probabilidad de que un fragmento haya sido generado por un modelo de lenguaje (incluido texto parafraseado o editado) frente a texto escrito por humanos. Se construye sobre Qwen/Qwen3.5-0.8B, un modelo base de 0,8 mil millones de parametros, mediante un adaptador LoRA entrenado con los frameworks PEFT y Unsloth. El problema que aborda es la deteccion robusta de texto sintetico en entornos donde los detectores convencionales degradan su rendimiento: dominios no vistos durante el entrenamiento, texto de modelos como GPT-4 y ataques adversariales de evasion.

Su relevancia practica radica en la combinacion de tamano reducido (el repositorio del adaptador ocupa aproximadamente 0,1 GB y se distribuye en formato safetensors, con versiones GGUF publicadas aparte) y un rendimiento competitivo frente a detectores mas grandes y especializados. El modelo devuelve una puntuacion continua de 0 a 1 o una respuesta binaria "ai"/"human" mediante un prompt de sistema, lo que facilita su integracion en pipelines de moderacion de contenido, integridad academica y auditoria editorial. La ventana de contexto y los tipos de cuantizacion concretos no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5-0.8B con adaptador LoRA (PEFT); inferencia como modelo generativo de clasificacion via prompt |
| Parametros totales | 0,8 mil millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion usa los primeros 2.000 caracteres de cada texto) |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (Privoid-ai/Privoid-AIDetect-Qwen3.5-0.8B-GGUF); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) y GGUF |

## Arquitectura y entrenamiento
El modelo no es una red clasificadora dedicada, sino un adaptador LoRA de bajo rango aplicado sobre Qwen/Qwen3.5-0.8B. La clasificacion se realiza mediante un prompt de sistema que instruye al modelo a responder con una unica palabra ("ai" o "human"), y la puntuacion continua se obtiene a partir de los logits asociados a esos dos tokens. Esta configuracion permite reutilizar la capacidad de comprension del modelo base sin anadir cabezas de clasificacion nuevas. El adaptador se entreno con Unsloth y PEFT, y se carga con `PeftModel.from_pretrained` sobre el modelo base en precision bfloat16.

El entrenamiento utiliza los conjuntos MAGE (yaful/MAGE) y RAID (liamdugan/raid), eliminando los textos de test para evitar contaminacion. El objetivo declarado es mantener la precision ante texto parafraseado, dominios no vistos y once tipos de ataque adversarial de RAID. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Deteccion de texto generado por IA con devolucion de puntuacion de 0 a 1 o clasificacion binaria "ai"/"human".
- Robustez frente a parafraseo del texto original generado por IA.
- Evaluacion de dominios no vistos durante el entrenamiento (MAGE out-of-distribution y dominios adicionales de RAID).
- Resistencia a ataques adversariales de evasion, con la suite de 11 ataques de RAID.
- Procesamiento de fragmentos de texto de hasta 2.000 caracteres segun la metodologia de evaluacion publicada.
- Clasificacion de texto en ingles exclusivamente.
- Funcionamiento sin conexion mediante los ficheros GGUF del repositorio complementario.
- No dispone de capacidades de tool calling, agentes, vision ni audio documentadas.

## Casos de uso
- Integridad academica: filtrar trabajos y redacciones sospechosas de generacion automatica en plataformas educativas. El modelo ofrece una puntuacion continua que permite revisar manualmente trabajos en rangos intermedios en lugar de aplicar un umbral binario.
- Moderacion de contenido en plataformas de publicacion: detectar articulos o comentarios generados masivamente por bots, usando el score como senal en un pipeline de revision previa a publicacion.
- Auditoria editorial: verificar la autoria humana de articulos de freelancers o colaboradores antes de su publicacion, aprovechando la resistencia a parafraseo del modelo.
- Deteccion de spam en foros y redes sociales: clasificar publicaciones en ingles para marcar contenido automatizado antes de su difusion masiva.
- Control de calidad en datasets de entrenamiento: marcar automaticamente fragmentos de texto generados por modelo dentro de grandes corpus recopilados de la web para evitar contaminacion en la fase de cura de datos.
- Despliegue local en entornos con restricciones de privacidad: con los ficheros GGUF publicados, el modelo puede ejecutarse en equipos sin GPU o sin conexion para analizar documentos sensibles sin enviarlos a servicios externos.
- Evaluacion de proveedores de contenido: las agencias de verificacion pueden incorporar el modelo como primer filtro en sistemas de deteccion de desinformacion generada por IA.

## Benchmarks y rendimiento

| Conjunto de test | Textos | Qwen3.5-0.8B (base) | OpenAI RoBERTa-large detector | Mozilla Fakespot RoBERTa | desklib AI detector v1.01 | Privoid AIDetect 0.8B |
|---|---|---|---|---|---|---|
| MAGE test (in-domain) | 6.000 | 51,6 | 76,8 | 76,8 | 92,8 | 97,9 |
| MAGE unseen domains + GPT-4 | 1.562 | 32,4 | 64,0 | 96,4 | 98,6 | 97,5 |
| MAGE paraphrased (GPT-4) | 2.362 | 43,4 | 70,8 | 86,3 | 86,2 | 84,3 |
| RAID held-out docs (with attacks) | 6.000 | 46,5 | 71,8 | 94,7 | 95,2 | 98,9 |
| RAID extra domains (unseen) | 6.000 | 50,6 | 63,5 | 83,3 | 82,5 | 89,8 |

| Modelo | Tamano (B) | AUROC medio (5 conjuntos) | AUROC medio (3 conjuntos no vistos) | Porcentaje de texto IA detectado al 5 % de falsos positivos |
|---|---|---|---|---|
| Privoid AIDetect 0.8B | 0,8 | 93,7 | 90,5 | 68,7 |
| desklib AI detector v1.01 | 0,43 | 91,1 | 89,1 | 64,3 |
| Mozilla Fakespot RoBERTa | 0,13 | 87,5 | 88,7 | 60,8 |
| OpenAI RoBERTa-large detector | 0,36 | 69,4 | 66,1 | 20,4 |
| Qwen3.5-0.8B (base) | 0,8 | 44,9 | 42,1 | 3,4 |

Notas de metodologia declaradas por el autor: las metricas AUROC no han sido verificadas de forma independiente; los resultados de RAID proceden de documentos de entrenamiento reservados y no de la particion oculta oficial, por lo que no son numeros de leaderboard; los resultados MAGE test (in-domain) son de distribucion de entrenamiento para Privoid AIDetect.

## Requisitos de hardware
- VRAM estimada: el modelo base de 0,8 mil millones de parametros en bfloat16 ocupa aproximadamente 1,6 GB de pesos, con picos de inferencia de unos 2-3 GB segun la longitud de entrada; el adaptador LoRA apenas anade decenas de megabytes.
- Tarjetas recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- GPU de consumo: cabe con holgura en GPU de consumo como RTX 3050, RTX 3060, GTX 1660 Super o incluso en CPU via GGUF.
- Opciones de despliegue: transformers junto a peft para inferencia con adapter; llama.cpp y Ollama mediante los ficheros GGUF del repositorio complementario; vLLM y TGI no estan documentados pero el modelo base Qwen3.5-0.8B es compatible con ellos.
- Latencia y throughput: no se han publicado cifras. Como referencia estructural, un modelo de 0,8 mil millones de parametros suele generar respuestas de un token de forma subsegunda en GPU de gama media, pero no hay medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros (B) | AUROC medio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Privoid AIDetect 0.8B | 0,8 | 93,7 | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| desklib AI detector v1.01 | 0,43 | 91,1 | No disponible en esta ficha | Hugging Face |
| Mozilla Fakespot RoBERTa | 0,13 | 87,5 | No disponible en esta ficha | Hugging Face y GitHub (ApolloDFT) |
| OpenAI RoBERTa-large detector | 0,36 | 69,4 | No disponible en esta ficha | Hugging Face |

Diferencias clave: Privoid AIDetect dobla en parametros al resto salvo el modelo base Qwen3.5-0.8B, y logra el mejor AUROC medio (93,7) frente a desklib (91,1) y Fakespot (87,5). Los tres modelos competitivos se entrenaron sobre RAID segun la model card, lo que limita la comparacion limpia en esa particion. La ventaja mas solida de Privoid AIDetect se observa en el punto operativo de 5 % de falsos positivos: detecta el 68,7 % del texto generado por IA, frente al 64,3 % de desklib y el 60,8 % de Fakespot. El modelo base sin adaptador (Qwen3.5-0.8B) rinde cerca del azar (AUROC 44,9), lo que confirma que el adaptador es el componente responsable de la tarea.

## Limitaciones y advertencias
- Solo soporta texto en ingles. Textos en otros idiomas no han sido evaluados.
- La clasificacion utiliza un prompt de sistema y los logits de los tokens "ai" y "human"; la puntuacion final puede ser sensible a la plantilla exacta de prompt, al recorte a 2.000 caracteres y a la tokenizacion.
- Los AUROC publicados no han sido verificados de forma independiente y proceden de particiones de datos reservadas, no de los leaderboards oficiales de RAID.
- Riesgo de alucinacion irrelevante para la tarea de clasificacion, pero el modelo puede fallar en textos ambiguos, editados manualmente a partir de IA o escritos por humanos con estilos muy regulares.
- La deteccion de parafraseo con GPT-4 muestra el AUROC mas bajo del modelo (84,3), inferior a desklib (86,2) en ese conjunto.
- El modelo se entreno sobre MAGE y RAID, por lo que los resultados en MAGE test (in-domain) no representan un test limpio.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar las condiciones de los datasets MAGE y RAID utilizados en el entrenamiento si el uso va a ser comercial.
- No se documentan requisitos de atribucion, clausulas de no responsabilidad ni recomendaciones de calibracion para el umbral de decision.
- En entornos de produccion debe combinarse con revision humana: el punto operativo al 5 % de falsos positivos implica que aproximadamente una de cada veinte muestras humanas se marcaria como generada por IA.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-AIDetect-Qwen3.5-0.8B
- Version GGUF: https://huggingface.co/Privoid-ai/Privoid-AIDetect-Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Informe tecnico de Mozilla Fakespot ApolloDFT (referenciado): https://github.com/FakespotAILabs/ApolloDFT/blob/main/apollo-text.md
- Resultados detallados del autor: benchmark/results.json dentro del repositorio del modelo
