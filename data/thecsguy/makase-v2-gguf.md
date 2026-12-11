# thecsguy/makase-v2-GGUF

## Resumen

Makase 135M v2 es un modelo de lenguaje especializado en la traducción de instrucciones en lenguaje natural a comandos de configuración del escritorio Linux Omarchy (basado en Hyprland). Lo desarrolla thecsguy como componente del plugin Makase, que añade un cuadro de texto al escritorio donde el usuario escribe lo que quiere cambiar y el modelo lo convierte en una a tres acciones de una lista fija.

Técnicamente es un ajuste fino (fine-tuning) de SmolLM2-135M al que se le ha recortado el vocabulario de 49.152 a 6.144 tokens y se ha entrenado sobre aproximadamente 496.000 ejemplos, promediando cinco ejecuciones de entrenamiento en un único conjunto de pesos. El resultado se cuantiza a Q4_0, ocupando 64 MB, y funciona en CPU.

Es relevante por su enfoque extremo de especialización: no es un modelo conversacional, sino un generador de DSL (lenguaje específico de dominio) con gramática restringida que produce respuestas de 6,7 tokens de media frente a los 13,0 del modelo anterior, reduciendo el coste de inferencia a un tercio. Su licencia Apache 2.0 y su tamaño lo hacen desplegable en cualquier equipo sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M) |
| Parametros totales | 109.742.400 (aproximadamente 110 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt corto: system + una linea de usuario) |
| Tipos de cuantizacion | Q4_0 (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M, un transformer decoder-only de 135 M de parámetros. El ajuste principal consiste en reducir el vocabulario de 49.152 a 6.144 tokens, lo que recorta drásticamente la matriz de embeddings y acelera la generación, y en un fine-tuning completo de todos los pesos sobre unos 496.000 ejemplos de pares instrucción-acción. Se promediaron cinco ejecuciones de entrenamiento independientes (model averaging) en un único conjunto de pesos, técnica que suele mejorar la robustez y reducir la varianza del ajuste.

La innovación clave no está en la arquitectura sino en la integración con el runtime: el binario Makase decodifica bajo una gramática construida dinámicamente a partir de la allowlist de comandos, los temas y fuentes instalados y las palabras del propio prompt del usuario. Esto garantiza que nombres de aplicaciones, URLs y mensajes de recordatorio provengan literalmente del texto de entrada, evitando que el modelo invente o deforme identificadores. El formato de respuesta es un DSL compacto de una línea por acción (prefijos C, M, B, U, S, A, Q, H) en lugar del JSON de versiones anteriores.

## Capacidades

- Traducción de instrucciones en lenguaje natural a comandos `omarchy` (62 reglas de comando).
- Apertura de entradas del menú Omarchy (214 entradas cubiertas).
- Generación de keybindings de Hyprland con 58 acciones de ventana y comandos en allowlist (prefijo B).
- Eliminación de keybindings existentes (prefijo U).
- Modificación de 61 ajustes de Hyprland y escritorio: temas, fuentes, fondos, barra, dock, gaps, bordes, opacidad, touchpad, teclado, tiempos de idle, reloj, volumen, brillo, night light, Bluetooth, perfiles de energía, recordatorios, apps por defecto, capturas, instalación/desinstalación de apps y acciones de sesión.
- Autostart de programas al iniciar sesión (prefijo A).
- Generación de preguntas de aclaración (27 preguntas fijas, prefijo Q) cuando falta un detalle.
- Generación de mensajes de rechazo (8 razones fijas, prefijo H) cuando la petición excede el ámbito del plugin.
- Manejo de hasta tres cambios por petición (una línea por cambio); cuatro o más producen el mensaje de handoff.
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni modo thinking; no es un modelo de chat.

## Casos de uso

- Control del escritorio por lenguaje natural: el usuario escribe "move the bar to the bottom" y el modelo emite `C bar position bottom`, que el binario ejecuta. Adecuado por su latencia mínima en CPU y su salida restringida por gramática.
- Configuración de temas y fondos: "tokyo night" se traduce a `C theme set Tokyo Night`; la lista de temas válidos se inyecta en el prompt desde la máquina del usuario, de modo que el modelo solo elige entre los instalados.
- Creación de atajos de teclado: "super shift y opens youtube" produce `Bw SUPER+SHIFT+Y|youtube`, con la URL y el nombre de app extraídos literalmente del texto del usuario.
- Ajuste de parámetros del sistema: "increase the mouse speed by 50%" genera `S input.sensitivity up 50%`, cubriendo cambios absolutos, relativos o vuelta al valor por defecto en 61 ajustes.
- Recordatorios: "remind me in 10 min to call mom" se convierte en `C reminder 10 call mom`, con el mensaje garantizado como una secuencia de palabras del propio prompt.
- Instalación y gestión de aplicaciones: "M install.editor.zed" abre la entrada correspondiente del menú Omarchy, útil para flujos de incorporación de nuevos usuarios.
- Asistencia en escritorios Linux personalizados: integrable en cualquier distribución con Hyprland mediante el plugin de Omarchy, sin necesidad de GPU ni de conexión a servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos a través del binario Makase 0.4 con la gramática activada. Una fila cuenta solo si la respuesta completa coincide. La última columna corresponde al modelo anterior de 105 MB (Makase 0.3.2) con su propio binario.

| Test | Filas | 64 MB (v2) | 105 MB (v1) |
|---|---|---|---|
| Quinto conjunto manual | 140 | 139 | 140 |
| Cuarto conjunto manual | 131 | 129 | 128 |
| Tercer conjunto manual | 114 | 111 | 111 |
| Segundo conjunto manual | 176 | 175 | 174 |
| Primer conjunto manual | 191 | 190 | 186 |
| Total cinco conjuntos | 752 | 744 | 739 |
| Nombres no vistos | 420 | 420 | 420 |
| Filas generadas retenidas | 600 | 599 | 597 |
| Nombres no vistos, segundo conjunto | 420 | 420 | 420 |
| Recordatorios con tareas no vistas | 120 | 120 | 120 |
| Filas generadas retenidas, segundo conjunto | 1.200 | 1.191 | 1.190 |

La model card advierte que estos números incluyen el binario y el modelo juntos: el binario 0.4 aplica tres reglas de post-procesado que corrigen o sustituyen respuestas del modelo (reclasificación de keybindings web frente a programas, detección de programas de terminal entre 128 conocidos y tratamiento de peticiones que son solo un nombre de aplicación). Sin gramática, el modelo puede escribir mal nombres que no ha visto.

## Requisitos de hardware

- VRAM: no requiere GPU; el archivo Q4_0 de 64 MB cabe en memoria RAM de cualquier equipo.
- GPU recomendadas: ninguna necesaria. Funciona en CPU; cualquier GPU compatible con llama.cpp puede usarse pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo, integrada o no, y en Raspberry Pi y equipos de gama baja.
- Despliegue: llama.cpp (formato nativo GGUF), con integración específica mediante el binario Makase y su plugin de Omarchy. Compatible con endpoints según los tags del repositorio.
- Latencia y throughput: la model card indica que las respuestas pasan de 13,0 a 6,7 tokens de media, de modo que la generación tarda aproximadamente un tercio que la versión anterior. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Makase 135M v2 | 110 M | no disponible | DSL de escritorio Omarchy/Hyprland | Apache 2.0 | GGUF Q4_0, 64 MB |
| Makase 135M v1 (0.3.2) | no disponible (archivo de 105 MB) | no disponible | Salida JSON para Makase | Apache 2.0 | GGUF en thecsguy/makase-GGUF |
| SmolLM2-135M (base) | 135 M | 8.192 tokens (según model card del base) | Modelo de lenguaje general | Apache 2.0 | safetensors, GGUF, multiples cuantizaciones |

La comparación con modelos de propósito general no es directa: Makase v2 no compite en benchmarks de conocimiento o razonamiento, sino en precisión de coincidencia exacta sobre un dominio cerrado. Frente a su versión anterior, mejora la precisión global (744/752 frente a 739/752), reduce el tamaño del archivo un 39 % y acorta las respuestas a la mitad. No se dispone de datos de benchmarks frente a otros modelos especializados en generación de comandos, por lo que esa comparativa se considera no disponible.

## Limitaciones y advertencias

- No es un modelo de chat: solo fue entrenado para emitir de una a tres líneas de acciones; cualquier otro uso producirá salidas sin sentido.
- Solo soporta inglés; las peticiones en otros idiomas no están cubiertas por el entrenamiento.
- Depende críticamente de la gramática del binario Makase: sin ella puede escribir mal nombres de aplicaciones, temas o URLs que no haya visto.
- El alcance está limitado a 62 comandos omarchy, 214 entradas de menú y 61 ajustes; las peticiones fuera de ese ámbito generan un mensaje de handoff, no una acción.
- Máximo de tres cambios por petición; cuatro o más se rechazan con el mensaje correspondiente.
- Riesgo de alucinación mitigado pero no eliminado: la gramática restringe la forma de la salida, no la semántica de la elección.
- Sesgos: no se documentan evaluaciones de sesgo; al estar entrenado sobre un dominio técnico acotado, el riesgo de sesgos sociales es bajo pero no se ha medido.
- Los resultados publicados mezclan modelo y binario, por lo que no aíslan la contribución pura del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo solo es funcional dentro del ecosistema Makase/Omarchy; su valor fuera de él es prácticamente nulo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thecsguy/makase-v2-GGUF
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Repositorio de Makase: https://github.com/itsthecsguy/makase
- Plugin de Omarchy: https://github.com/itsthecsguy/omarchy-makase
- Modelos anteriores (Makase 0.1 a 0.3.2): https://huggingface.co/thecsguy/makase-GGUF
