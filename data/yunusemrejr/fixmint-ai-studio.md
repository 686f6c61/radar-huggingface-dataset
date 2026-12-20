# yunusemrejr/fixmint-ai-studio

## Resumen

Fixmint AI Studio es un paquete de seis pequenos clasificadores y politicas de decision implementados como modulos WebAssembly que se ejecutan integramente en el navegador. Lo desarrolla el usuario yunusemrejr y se publica bajo licencia MIT en Hugging Face. El problema que resuelve es el de realizar tareas de enrutamiento y clasificacion de texto e imagen sin enviar datos a un servidor: cada modulo tiene su propia memoria, no importa nada del exterior y no necesita descargar pesos ni hacer llamadas de inferencia una vez los ficheros estan en el dispositivo.

Los cinco clasificadores de texto (reef, orbit, desk, note y tint) asignan una entrada a una de varias categorias o se abstienen, mientras que light elige una curva tonal a partir de un histograma de luminancia. Dos helpers adicionales aplican una mezcla de color en C y resuelven referencias contextuales breves en Rust. El host en JavaScript contiene el banco de respuestas en ingles, exportadores de formato, prompts de ejemplo y reglas de ambiguedad.

Es relevante ahora por su enfoque de privacidad por diseno y despliegue ultraligero: el repositorio ocupa 0,0 GB y los modelos son redes de 16 unidades con pesos de 8 bits firmados embebidos en el binario, lo que permite ejecutar clasificacion local en cualquier navegador moderno sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequena con indicadores dispersos de presencia de palabras, pooling recortado sobre un grafo de senales construido a mano, capa ReLU aprendida de 16 unidades y cabeza de accion aprendida; light usa 16 bins de luminancia normalizados y una red ReLU de 12 unidades |
| Parametros totales | No disponible (pesos de 8 bits firmados embebidos en el modulo C++; no se declara el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el host retiene el sujeto actual y como maximo 20 turnos en la pestana |
| Tipos de cuantizacion | Pesos de 8 bits firmados embebidos; light usa una escala fija de 512 |
| Idiomas soportados | Ingles (vocabulario pequeno con limites de palabra ASCII exactos) |
| Licencia | MIT (paquete del modelo, codigo y pesos; la web y marca Fixmint son separadas) |
| Formato de pesos | WebAssembly (.wasm) con pesos embebidos en el modulo; helpers en C y Rust |

## Arquitectura y entrenamiento

Los cinco clasificadores de texto comparten un diseno comun: indicadores dispersos de presencia de palabras, pooling recortado sobre un grafo de senales construido manualmente, una capa ReLU aprendida de 16 unidades y una cabeza de accion aprendida. Cada episodio de entrenamiento muestrea senales y a veces un distractor no relacionado; la accion objetivo es el unico grupo activo o la abstencion. Se trata de supervision sintetica de enrutamiento, y el vocabulario y la guarda dura hacen la mayor parte del trabajo. El autor declara explicitamente que una linea base de reglas podria resolver la tarea de enrutamiento limpia y que no se reclama comprension general del lenguaje ni ventaja medida sobre reglas.

El entrenamiento combina dos fases: los primeros 6.000 ejemplos usan actualizaciones de entropia cruzada supervisada, y los 12.000 restantes usan un bandido contextual de un paso con REINFORCE, una linea base de recompensa movil y una penalizacion menor para el rechazo cauteloso que para una accion erronea. Cada guia recupera hechos escritos y selecciona un segmento para una pregunta soportada, pudiendo elegir el hecho equivocado. El modelo light recibe 16 bins de luminancia normalizados, ejecuta una red ReLU de 12 unidades y elige un ajuste firmado de -2 a 2; se entrena con mezclas de dos superficies sinteticas con ruido y sesgo de exposicion, con 600 lotes de warm start (mejor de cinco acciones candidatas) y 1.200 lotes adicionales de aprendizaje por recompensa relativa a no tocar la imagen, con una perdida que combina error absoluto medio de luminancia y un pequeno coste de ajuste.

## Capacidades

- Clasificacion de texto en categorias fijas o abstencion: reef (ocho temas de vida marina), orbit (ocho temas del sistema solar), desk (seis colas de soporte), note (accion, decision, riesgo, pregunta o reunion) y tint (ocho operaciones de color).
- Seleccion de curva tonal a partir de un histograma de luminancia (light), con ajuste firmado de -2 a 2 aplicado por canal de color.
- Mezcla de color en C y resolucion de referencias contextuales breves en Rust como helpers adicionales.
- Recuperacion de hechos escritos y seleccion de segmento para preguntas soportadas en las guias reef y orbit.
- Exportacion de formato y reglas de ambiguedad en el host JavaScript.
- Ejecucion local en navegador via WebAssembly, con memoria propia por modulo y sin importaciones externas.
- No dispone de tool calling, function calling, capacidad de agentes, razonamiento multi-paso general ni vision generativa; no sintetiza contenido de imagen.

## Casos de uso

- Clasificacion de mensajes de soporte en el navegador: desk.wasm ordena un mensaje en una de seis colas (por ejemplo, facturacion) sin enviar el texto a un servidor, adecuado para entornos con requisitos de privacidad estrictos.
- Triage de notas de reunion: note.wasm etiqueta una linea como accion, decision, riesgo, pregunta o reunion, util para herramientas de toma de notas locales que no quieren depender de una API.
- Enrutamiento de preguntas educativas: reef.wasm y orbit.wasm eligen entre ocho temas o se abstienen, adecuados para asistentes infantiles o guias de ciencias con respuestas de un banco local en ingles.
- Seleccion de operacion de color en editores de imagen web: tint.wasm elige una de ocho operaciones (por ejemplo, tinte rojo) y aplica la mezcla en C localmente, sin subir la foto.
- Autoajuste de iluminacion: light.wasm analiza un histograma de 16 bins y elige una curva tonal, util para correcciones rapidas en el cliente que preservan el alfa y escalan con un control deslizante.
- Demostraciones y prototipos sin backend: los modulos se instancian con Node.js o en el navegador sin descargar pesos, lo que sirve para pruebas de concepto de clasificacion local y para verificar reproducibilidad con SHA256SUMS.
- Resolucion de referencias contextuales breves: el helper en Rust mantiene el sujeto actual y hasta 20 turnos en la pestana, adecuado para conversaciones cortas de guia tematica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion proporcionado es del modelo light: sobre 2.048 histogramas sinteticos frescos del mismo generador, la politica cuantizada en Python obtuvo una perdida media de 0,10035 frente a 0,17192 de dejar la entrada sin cambios, usando la curva completa. Es una simulacion sin estudio de preferencia humana ni benchmark independiente de camaras.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; los modulos son WebAssembly de pocos kilobytes con pesos de 8 bits embebidos y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no se requiere GPU; la inferencia corre en CPU dentro del navegador o en Node.js.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; no hay requisito de aceleracion.
- Opciones de despliegue: navegador con WebAssembly, Node.js (ejemplo con `node demo.mjs`), y reconstruccion con Python 3 y NumPy 2.3.5, Clang y wasm-ld 21, Rust 1.96 con target wasm32-unknown-unknown, GNU sha256sum y Node 24. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que los tiempos impresos son mediciones locales de llamada en caliente, excluyendo descarga, inicializacion, renderizado y decodificacion de imagen.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (clasificadores WebAssembly locales de enrutamiento) en la informacion disponible.

## Limitaciones y advertencias

- Vocabulario ingles pequeno con limites de palabra ASCII exactos: la mayoria de frases fuera de los ejemplos y grupos de senales listados quedan fuera de su alcance.
- Puede fallar en parafrasis y negacion; los grupos mezclados se rechazan explicitamente.
- Los logits de la exportacion de puntuacion son enteros sin calibrar; el indice devuelto debe tratarse como una sugerencia.
- El autor declara que no se reclama comprension general del lenguaje ni ventaja medida sobre reglas; una linea base de reglas podria resolver la tarea limpia.
- Las guias pueden seleccionar el hecho equivocado al recuperar informacion.
- light puede aclarar siluetas intencionales u oscurecer nieve; se recomienda conservar el original.
- No usar para eliminacion automatica, moderacion, acceso a cuentas ni otras acciones consecuentes.
- Licencia MIT para el paquete del modelo, codigo y pesos; la web y marca Fixmint tienen licencia separada.
- Las diferencias de toolchain y librerias numericas pueden afectar a los hashes binarios.

## Enlaces

- Hugging Face: https://huggingface.co/yunusemrejr/fixmint-ai-studio
- Demo en navegador: https://fixmint.cc/ai-studio
- NOAA Ocean Service: https://oceanservice.noaa.gov/facts/sponge.html
- Smithsonian Ocean: https://ocean.si.edu/ocean-life
- NASA Solar System: https://science.nasa.gov/solar-system/
