# ONECREW/teemora-crowd-studio

## Resumen

TEEMORA Crowd Studio v1.1.0 es una extensión open-core para Blender 4.2/5.x que combina simulación de multitudes mediante Geometry Nodes con un compilador local de prompts para seis motores de generación de vídeo por IA (Wan 2.2, Seedance 2.0/2.5, Kling 2.0/3.0, LTX-2.5, Runway Gen-4 y MiniMax H3). La desarrolla ONE CREW Studio / NVESTED REALITY LLC y resuelve un problema concreto del flujo de trabajo VFX y de cine generado por IA: las multitudes renderizadas o generadas tienden a sincronizarse (reacciones idénticas en el mismo fotograma en un público, avances uniformes en una carga de tropas), lo que obliga a repetir renders y recortar planos en montaje.

El componente gratuito (Free Core, licencia GPL-3.0-or-later) incluye cuatro presets autónomos de multitud (Battle Clash / Horde Siege, Live Studio Audience, Tactical Squad Blitz y Urban Evacuation), auditoría aérea y de naves capitales con 6-DOF, un intercambiador de mallas en un clic y el compilador de prompts con un linter de 30 reglas ("Clone-Killer" y "Action Pace Lock"). No es un modelo de pesos: el repositorio de Hugging Face tiene un tamaño de 0.0 GB y no contiene pesos entrenados, sino el paquete distribuible de la extensión.

La relevancia actual radica en que permite preparar y validar prompts de multitud de forma local, sin claves de API ni cuentas en la nube, y requiere únicamente el Python y NumPy incluidos en Blender. La versión Pro Studio (69 dólares, pago único) añade una aplicación web local de prompts, QA de vídeo con un clasificador ML empaquetado, exportadores CSV para UE5 Niagara y Houdini Z-up y una licencia comercial no GPL de hasta 10 puestos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de red neuronal: extensión de Blender (Geometry Nodes `Instance on Points` con atributos por punto `rot_z` y `scale_v`, manejador `frame_change_post` con `foreach_set`) más compilador de prompts y linter de 30 reglas |
| Parámetros totales | No disponible (el repositorio ocupa 0.0 GB; no hay pesos publicados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponibles |
| Licencia | GPL-3.0-or-later (Free Core); licencia comercial no GPL para Pro Studio |
| Formato de pesos | No aplica; distribución como `teemora_crowd_studio_v1_1_0.zip` para Blender |

## Arquitectura y entrenamiento

El núcleo técnico es una extensión de Blender 4.2 LTS a 5.2+ LTS escrita para el Python y NumPy incluidos en el propio Blender, sin instalaciones de pip. La simulación se apoya en Geometry Nodes: instanciación de mallas en puntos con atributos por instancia (`rot_z` para orientación y `scale_v` para variación de escala) y un manejador `frame_change_post` que actualiza las instancias con `foreach_set`, lo que permite arrastrar la línea de tiempo con fluidez. Cada preset implementa lógica propia: en Battle Clash / Horde Siege hay terreno de cresta 3D, pilares de cobertura, evitación por hash espacial, choques cuerpo a cuerpo, rutas de moral y bajas persistentes; en Live Studio Audience hay graderío anfiteatral curvo, coloración de grafos para que ningún vecino adyacente comparta estilo de reacción, una onda de contagio acústico escalonada y un decaimiento emocional natural.

La v1.1.0 añade auditoría de armas combinadas (aviación de combate 6-DOF, blindados en cobertura, andanadas horizontales aire-aire de naves capitales con escombros en caída, bloqueo de alianza con 0 % de fuego amigo y validador de cámara de eje de batalla a 180 grados) y personas civiles con histéresis de huida, personas héroe variables, rapport y barreras de peligro en el preset Urban Evacuation. En el lado de IA generativa, el compilador de prompts traduce la escena a indicaciones para seis motores de vídeo (Wan 2.2, Seedance 2.0/2.5, Kling 2.0/3.0, LTX-2.5, Runway Gen-4, MiniMax H3) y las filtra con un linter de 30 reglas que detecta clones y bloquea ritmos de acción incoherentes. No hay información sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones como decodificación especulativa: el proyecto no entrena modelos de lenguaje.

## Capacidades

- Colocación y animación de multitudes en Blender mediante Geometry Nodes con atributos por instancia (`rot_z`, `scale_v`) y actualización rápida en la línea de tiempo.
- Cuatro presets de multitud: Battle Clash / Horde Siege, Live Studio Audience, Tactical Squad Blitz y Urban Evacuation.
- Evitación de colisiones mediante hash espacial, choques cuerpo a cuerpo, rutas de moral y bajas persistentes en escenarios de batalla.
- Público de estudio con coloración de grafos para eliminar reacciones idénticas entre vecinos y contagio acústico escalonado.
- Auditoría aérea, de blindados y de naves capitales con combate 6-DOF, bloqueo de fuego amigo al 0 % y validador de cámara de eje de batalla.
- Personas civiles con histéresis de huida, personas héroe variables, rapport y barreras de peligro.
- Intercambiador de mallas en un clic para sustituir personajes o props por mallas propias.
- Compilador de prompts para seis motores de vídeo por IA (Wan 2.2, Seedance 2.0/2.5, Kling 2.0/3.0, LTX-2.5, Runway Gen-4, MiniMax H3).
- Linter de 30 reglas ("Clone-Killer" y "Action Pace Lock") integrado en Blender.
- En Pro Studio: aplicación web local de prompts sin Blender, QA de vídeo con clasificador ML empaquetado (USE / USE-TRIM / SKIP) y exportadores CSV para UE5 Niagara y Houdini Z-up.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni capacidades multilingües documentadas.

## Casos de uso

- Multitudes de batalla para cine o series de bajo presupuesto: el preset Battle Clash / Horde Siege genera terreno de cresta, cobertura, choques y bajas persistentes sin re-renderizar en la nube, lo que reduce el coste de créditos de render en producciones indie.
- Públicos de podcast o programa de entrevistas: el preset Live Studio Audience usa coloración de grafos y contagio acústico escalonado para que las reacciones no se sincronicen en el mismo fotograma, evitando el efecto de "muñecos de cuerda".
- Cine generado por IA con motores de vídeo: el compilador traduce la escena a prompts para Wan 2.2, Seedance, Kling, LTX-2.5, Runway Gen-4 o MiniMax H3 y el linter de 30 reglas filtra prompts que producen clones o ritmos de acción incoherentes antes de gastar créditos.
- Previsualización de escenas de evacuación urbana: el preset Urban Evacuation con histéresis de huida, personas héroe variables y barreras de peligro sirve para bloquear planos y masas antes del render final.
- Auditoría de secuencias aéreas y navales: el módulo de armas combinadas con 6-DOF, andanadas de naves capitales y validador de cámara a 180 grados permite comprobar coherencia de eje de batalla y ausencia de fuego amigo antes de pasar a producción.
- Integración en pipelines de motores de juego o DCC: la versión Pro Studio exporta CSV Z-up para UE5 Niagara y Houdini, de modo que la simulación de Blender se reutiliza como datos de entrada en el motor de partículas o en Houdini.
- Flujo de trabajo sin conexión en estudios pequeños: la instalación no requiere pip, claves de API ni cuentas en la nube, lo que encaja en entornos con políticas de seguridad estrictas o conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU porque el componente principal es una extensión de Blender que se ejecuta en CPU con el Python y NumPy incluidos.
- Software obligatorio: Blender 4.2 LTS hasta 5.2+ LTS.
- El QA de vídeo de Pro Studio incluye un clasificador ML empaquetado (procedente de Kaggle según la model card), pero no se detalla si requiere GPU ni sus requisitos de memoria.
- No hay datos de latencia ni de throughput; la model card solo indica que el manejador `frame_change_post` con `foreach_set` está pensado para un arrastre fluido de la línea de tiempo.
- Opciones de despliegue: instalación del ZIP desde `Edit > Preferences > Get Extensions > Install from Disk` o arrastrándolo a la ventana de Blender; la versión Pro añade una aplicación web local que se ejecuta en el navegador.
- No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de modelo que servir.

## Comparativa con modelos similares

| Herramienta | Enfoque | Contexto / escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| TEEMORA Crowd Studio v1.1.0 | Extensión de Blender con Geometry Nodes y compilador de prompts para 6 motores de vídeo | Multitudes de cientos de instancias (la model card cita escenas de 200 personas) | GPL-3.0-or-later (Free Core); comercial no GPL en Pro Studio (69 USD) | Hugging Face, GitHub Releases y Gumroad |
| Simulaciones de multitudes nativas de Blender (partículas, Geometry Nodes manuales) | Node-based sin lógica de contagio ni linter de prompts | Depende del grafo construido por el usuario | GPL (la propia de Blender) | Incluida en Blender |
| Houdini Crowds (SideFX) | Sistema de multitudes con agentes y comportamiento | Escala de producción VFX | Comercial | Licencia comercial de SideFX |
| UE5 Niagara | Sistema de partículas y multitudes en tiempo real | Escala de videojuego en tiempo real | Comercial (Unreal Engine) | Epic Games |

No se dispone de datos comparativos de rendimiento entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face tiene 0.0 GB y no contiene pesos de modelo; quien busque un modelo de IA para descargar y ejecutar no lo encontrará aquí.
- La etiqueta de librería `ltx` en Hugging Face no se corresponde con un modelo LTX: el proyecto es una extensión de Blender que genera prompts para LTX-2.5 entre otros motores.
- La licencia GPL-3.0-or-later del Free Core impone obligaciones de copyleft; para uso comercial en estudios, agencias o SaaS se requiere la licencia comercial de Pro Studio o contactar con el autor.
- La versión gratuita no incluye la aplicación web local de prompts, el QA de vídeo con clasificador ML ni los exportadores para UE5 Niagara y Houdini; esas funciones están restringidas a Pro Studio (69 USD, pago único).
- No hay información sobre sesgos, riesgos de alucinación ni evaluación de calidad de los prompts generados; el linter de 30 reglas es heurístico y no garantiza resultados correctos en los motores de vídeo.
- No se documentan idiomas soportados ni cobertura multilingüe de los prompts.
- No se detallan requisitos de hardware para el clasificador ML de QA de vídeo ni su procedencia exacta más allá de la mención a Kaggle.
- El proyecto está en versión 1.1.0 con 0 descargas y 0 likes en Hugging Face en la fecha de creación; no hay evidencia pública de adopción ni de soporte a largo plazo.
- La model card menciona soporte por correo electrónico y patrocinios, pero no se especifican SLA ni condiciones de soporte técnico.

## Enlaces

- Hugging Face: https://huggingface.co/ONECREW/teemora-crowd-studio
- GitHub Releases v1.1.0: https://github.com/DTNTERXKX/teemora-crowd-studio/releases/tag/v1.1.0
- Gumroad (Free Core y Pro Studio): https://nvestedreality.gumroad.com/l/one-crew-teemora
- Contacto de licencias comerciales y soporte: crew@nvestedreality.com
