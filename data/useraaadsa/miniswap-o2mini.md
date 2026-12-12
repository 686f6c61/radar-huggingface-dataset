# Useraaadsa/Miniswap-O2Mini

## Resumen

Miniswap-O2 Mini es un modelo de lenguaje de tipo decoder-only Transformer presentado por el usuario Useraaadsa en Hugging Face como companion ligero de Miniswap-O2. Segun la model card, el autor lo describe como un modelo de 3.000.000 de parametros empaquetado en un unico fichero JSON de `llm-maker` v2, orientado a experimentos locales rapidos sobre temas de programacion, STEM y contenido enciclopedico. Sin embargo, los pesos publicados en safetensors declaran 6.414 parametros totales, una discrepancia notable respecto a la cifra de la model card que conviene tener en cuenta.

El modelo se enmarca en la categoria de small language models con fines educativos y experimentales. Su arquitectura declarada es un Transformer decoder-only con RoPE, RMSNorm y SwiGLU, 4 capas, 3 cabezas de atencion, tamano oculto 192 y anchura FFN de 512, con un vocabulario de 6.400 tokens BPE hibrido y una longitud de contexto de 1.024 tokens. Solo soporta ingles y su licencia es MIT.

Su relevancia es limitada y muy acotada: no esta pensado para produccion, sino como banco de pruebas para flujos de trabajo single-JSON de `llm-maker` y demos locales. La model card advierte ademas que el cliente de demostracion responde mediante un solver aritmetico determinista, coincidencia por similitud de pares y recuperacion de conocimiento, en lugar de ejecutar un forward pass neuronal sobre los pesos exportados, lo que reduce aun mas su utilidad como modelo generativo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (RoPE + RMSNorm + SwiGLU), 4 capas, 3 cabezas |
| Parametros totales | 3.000.000 segun model card; 6.414 segun safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | int8 per-tensor con escalas float32, o float32 sin cuantizar |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo); JSON de `llm-maker` v2 en la distribucion del autor |

Otros datos declarados: tamano oculto 192, anchura FFN 512, vocabulario de 6.400 tokens (BPE hibrido), fichero `Miniswap-O2-Mini.json` de aproximadamente 3,9 MB en INT8 o unos 85 KB en JSON compacto.

## Arquitectura y entrenamiento

La arquitectura declarada es un Transformer decoder-only de 4 capas con 3 cabezas de atencion, normalizacion RMSNorm, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). El tamano oculto es 192 y la anchura de la capa feed-forward es 512, con un vocabulario de 6.400 tokens construido mediante un esquema BPE hibrido. La ventana de contexto es de 1.024 tokens y la precision de los pesos puede ser int8 per-tensor con escalas float32 o float32 sin cuantizar.

El entrenamiento, segun la model card, se basa en 72 pares pregunta-respuesta curados manualmente mas una base de conocimiento estructurada de 1.381 palabras que cubre programacion, matematicas, biologia, IA y entradas limpias de WikiText. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni se detalla el numero de tokens de entrenamiento. No se declaran innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles sobre temas acotados de programacion, matematicas, ciencia e IA.
- Cobertura declarada de HTML5, CSS Flexbox/Grid, JavaScript ES2024, TypeScript, Python y algoritmos basicos.
- Matematicas y logica: orden de operaciones, ecuaciones lineales, algebra, geometria, calculo basico y probabilidad.
- Ciencia e IA: estructura del ADN y transcripcion, self-attention, tokenizacion, SwiGLU y cuantizacion.
- Contenido enciclopedico destilado de WikiText (Du Fu, emperador Nerva, tecnica Dvorak, Manila, entre otros).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion con flujos single-JSON de `llm-maker`: el modelo sirve para probar la carga, serializacion y ejecucion de un modelo empaquetado en un unico fichero JSON de unos 3,9 MB en INT8, validando el pipeline antes de escalar a modelos mayores.
- Demos educativas locales en navegador: integrable en el sandbox de Miniswap-O2 Studio para mostrar como se alterna entre variantes de modelo y como se responde a preguntas de programacion o matematicas basicas.
- Banco de pruebas de cuantizacion: permite comparar el comportamiento con pesos int8 per-tensor frente a float32 en un modelo diminuto, util para docencia sobre tecnicas de cuantizacion.
- Ejercicios de repaso de fundamentos web: puede responder preguntas acotadas sobre HTML5, CSS Flexbox/Grid y JavaScript ES2024 dentro de su base de conocimiento, adecuado para material de autoaprendizaje guiado.
- Prototipado de interfaces de chat: sirve como backend de pruebas para validar la UI de un cliente conversacional sin coste de inferencia en GPU, dado su tamano minimo.
- Docencia sobre arquitecturas Transformer: sus 4 capas, 3 cabezas y dimensiones reducidas lo hacen util para inspeccionar pesos, activaciones y el efecto de RoPE, RMSNorm y SwiGLU en un modelo manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier configuracion; los pesos en float32 de un modelo de este tamano ocupan del orden de decenas de kilobytes segun la cifra de safetensors, y unos pocos megabytes segun la cifra de la model card.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU y en entornos embebidos.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp u Ollama si se convierte a GGUF, y el propio runtime de `llm-maker` v2 para el fichero JSON.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Miniswap-O2 Mini | 3.000.000 (model card) / 6.414 (safetensors) | 1.024 | en | MIT | Hugging Face |
| Miniswap-O2 | 17.000.000 | no disponible | en | no disponible | Hugging Face (referenciado en la model card) |
| Miniswap-1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia entre los 3.000.000 de parametros declarados en la model card y los 6.414 que reporta safetensors; conviene verificar los pesos antes de cualquier uso.
- Capacidad muy reducida: la model card reconoce que omite SQL avanzado, sistemas y secciones historicas o militares extendidas respecto a Miniswap-O2.
- Generacion de codigo multi-fichero o trivia factual fuera de su base de conocimiento puede ser incompleta o incorrecta.
- Solo soporta ingles, sin capacidades multilingues.
- El cliente de demostracion no ejecuta un forward pass neuronal sobre los pesos exportados, sino un solver aritmetico determinista, coincidencia por similitud de pares y recuperacion de conocimiento; el comportamiento observado en la demo no refleja necesariamente la inferencia real del modelo.
- Riesgo elevado de alucinacion fuera de los 72 pares y la base de 1.381 palabras del entrenamiento.
- No apto para produccion segun el propio autor.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias de ningun tipo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Useraaadsa/Miniswap-O2Mini
