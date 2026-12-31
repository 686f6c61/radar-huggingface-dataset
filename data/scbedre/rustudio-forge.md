# scbedre/rustudio-forge

## Resumen

Rustudio Forge es un servidor MCP (Model Context Protocol) publicado por el usuario scbedre bajo el identificador `scbedre/rustudio-forge`. No se trata de un modelo de lenguaje: es una infraestructura de herramientas que un agente de IA invoca para disenar interfaces de usuario y mapas de Roblox junto a Rustudio (web.rustudio.org), evitando el resultado tipico de "cajas moradas" y mapas de baja calidad. La version documentada, v0.2.0, expone 31 herramientas que cubren diseno de HUD, temas visuales, 31 componentes predefinidos, estados animados, un critico automatico con puntuacion 0-100, generacion de codigo Luau, construccion de mapas en 11 kits y tres modos, generacion de minimapas, subida de assets a Open Cloud y automatizacion de playtests.

El valor diferencial reside en el "criterio visual preincorporado": temas curados, materiales y paletas reales, presets de iluminacion y un modulo critico que evalua el resultado por dispositivo y por categoria (maquetacion, legibilidad, contraste, tactil, saturacion) antes de que cualquier cambio llegue al juego. Se sirve como Streamable HTTP en `https://rustudio-forge.onrender.com/mcp` y como SSE heredado en `/sse`.

No hay informacion sobre arquitectura de red neuronal, numero de parametros, licencia ni idiomas. El repositorio de Hugging Face tiene un tamano de 0.0 GB y no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servidor MCP con 31 herramientas, no es un modelo de lenguaje) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el README esta en ingles; la interfaz admite descripciones en lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio pesa 0.0 GB y no contiene pesos) |

## Arquitectura y entrenamiento

No aplica un esquema de entrenamiento de red neuronal: el componente es un servidor MCP que ofrece 31 herramientas a un agente de IA. Los modulos documentados son HUD/UI designer (`design_hud`, `preview_hud`, `lint_hud`, `get_luau`, `apply_hud`), temas (`modern_dark`, `cartoony_sim`, `scifi_neon`, `fantasy_rpg`, `fnf_rhythm`), 31 componentes predefinidos (barras de salud, estamina y mana, `xp_bar`, hotbar, monedas, minimapa, botones laterales, notificaciones, temporizador, `quest_tracker`, `boss_bar`, `killfeed`, `leaderboard`, `dialogue`, mira, municion, botones tactiles, tienda, ajustes, inventario, recompensas diarias, pantalla de carga, menu principal y el conjunto FNF), estados animados en un LocalScript `ForgeHudFX`, y un critico con autofix (`critique_hud`, `improve_hud`).

El generador de UI produce Luau con `ScreenGui`, dimensionado por `Scale`, restricciones de tamano y aspecto, layouts de lista y rejilla, `DeviceSafeInsets`, esquinas, trazos, degradados, `CanvasGroup`, sombras y brillos en capas, familias `Font.new`, `MinTextSize` 14 y la logica de posicionamiento descrita en el README: el sustantivo de componente actua como sujeto de la clausula y las relaciones espaciales ("under", "below", "above", "next to X", "under it") apilan el componente a continuacion de X sin colocarlo dos veces.

En el ambito 3D, `design_world_ui`, `preview_world_ui` y `apply_world_ui` generan `BillboardGui` (etiquetas de nombre con nivel y salud, numeros de dano, marcadores de mision, prompts de interaccion al estilo ProximityPrompt, etiquetas de mascota y de NPC) y `SurfaceGui` (letreros de tienda, clasificaciones, pantallas, letreros de puerta), con plantillas en `ReplicatedStorage.ForgeWorldUI` y un modulo con funciones `nameplate()`, `damage()`, `attach()`, `usePromptStyle()` y `leaderboard()`. El constructor de mapas (`design_map`, `preview_map`, `validate_map`, `get_luau`, `apply_map`) trabaja con 11 kits (forest, city, obby, arena, scifi, desert, snow, beach, dungeon, spooky, lava) en tres modos: `3d`, `2.5d` (vista `side` con capas de paralaje o vista `iso` con camara isometrica fija) y `2d` (vista `side` o `top`).

## Capacidades

- Diseno de HUD a partir de descripciones en lenguaje natural o JSON, con salida en Luau listo para `ScreenGui`.
- Temas visuales cerrados con una gramatica de marcos por tema (cristal y sombras en `modern_dark`, contorno toon en `cartoony_sim`, marcos achaflanados con neon en `scifi_neon`, doble borde dorado en `fantasy_rpg`, sticker en `fnf_rhythm`).
- Critica automatica del diseno con puntuacion 0-100 y calificacion A-F por dispositivo y por categoria, mas `improve_hud` para recolocar widgets y recortar hotbars que chocan con el joystick o el boton de salto.
- Extraccion de paletas mediante k-means (`theme_from_image`, `palette_colors`, `reference_image`) y mapeo a claves de tema.
- Gestion de versiones con IDs portables que codifican el diseno y sobreviven a reinicios de la instancia gratuita (`design_history`, `undo_design`).
- Vistas previas por dispositivo: `phone` (844x390 con notch y barra de inicio), `phone_small` (iPhone SE), `tablet`, `laptop`, `pc`, `console` (TV con area segura al 5%), respetando las reglas de layout de Roblox e incluyendo joystick y boton de salto en tactiles.
- Generacion de arte de UI 9-slice: paneles, botones, pastillas, ranuras, pista y relleno de barra, e iconos (`generate_ui_art`).
- Constructor de mapas con criticas propias: partes flotantes, z-fighting, costuras, partes enterradas, alcanzabilidad R15 y presupuestos; por modo anade comprobaciones de plataformas fuera de plano, golpes de techo, oclusores de camara y suelo de muerte (side), relleno por inundacion desde el spawn hasta la salida y todas las habitaciones (top), y oclusores altos (iso).
- Presets de iluminacion: day, sunset, night, neon, foggy, spooky, volcano, flat2d.
- Generacion de minimapas cenitales (clean, radar, parchment) con limites del mundo y Luau que conecta el minimapa al HUD.
- Subida de assets a Roblox Open Cloud (`connect_open_cloud`, `upload_asset`, `upload_status`), devolviendo `rbxassetid://...`.
- Automatizacion de playtest via MCP propio de Rustudio (`connect_rustudio`, `playtest`, `screenshot`, `read_output`, `inspect_live_hud`, `check_map_live`, `rustudio_call`).
- Utilidades de estado y seguridad: `forge_info` y `disconnect` (olvida las claves).
- Soporte de dos transportes MCP: Streamable HTTP y SSE heredado.

## Casos de uso

- Prototipado rapido de HUD de juego: un agente invoca `design_hud` con una descripcion en linguaje natural y obtiene Luau con `ScreenGui`, layouts y `DeviceSafeInsets`, aplicable con `apply_hud` directamente en el proyecto de Roblox.
- Revision automatica de calidad visual antes de publicar: `critique_hud` puntua 0-100 y asigna calificacion A-F por dispositivo y categoria, y `improve_hud` recoloca los widgets marcados y devuelve la puntuacion antes y despues, lo que permite integrar el control de calidad en un flujo previo al commit.
- Coherencia de tema entre pantallas y mapas: `theme_from_image` extrae una paleta k-means de una imagen de referencia y la mapea a claves de tema, de modo que HUD, `SurfaceGui` y elementos de mundo comparten la misma paleta.
- Creacion de mapas completos con validacion de jugabilidad: `design_map`, `preview_map`, `validate_map` y `apply_map` construyen un obby o arena en modo `3d`, `2.5d` o `2d`, con checkpoints, kill floors y monedas, y validan alcanzabilidad R15, partes flotantes y presupuestos antes de exportar.
- Integracion de un minimapa funcional: `generate_minimap` produce la imagen cenital y el Luau de enganche para que el minimapa del HUD se desplace con el jugador, y `upload_asset` publica la imagen en Open Cloud para obtener el `rbxassetid://`.
- Etiquetado de mundo 3D para RPG o simuladores: `design_world_ui` genera `BillboardGui` de etiquetas de nombre con nivel y salud, numeros de dano y marcadores de mision, mas `SurfaceGui` para letreros de tienda y clasificaciones, con plantillas reutilizables en `ReplicatedStorage.ForgeWorldUI`.
- Pipeline de assets e imagen de UI: `generate_ui_art` produce paneles y botones 9-slice que `upload_asset` sube y devuelve como IDs listos para asignar a `ImageLabel` y `ImageButton`.
- Verificacion en el juego real: `connect_rustudio`, `playtest`, `screenshot`, `read_output`, `inspect_live_hud` y `check_map_live` permiten a un agente abrir el playtest, capturar pantalla y leer la salida para validar el resultado tras `apply_hud` o `apply_map`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay requisitos de VRAM: el componente es un servidor MCP remoto, no un modelo de pesos.
- Endpoint alojado en Render en instancia gratuita; la primera peticion tras un periodo de inactividad puede tardar aproximadamente un minuto en despertar la instancia.
- Transportes: Streamable HTTP en `https://rustudio-forge.onrender.com/mcp` y SSE heredado en `https://rustudio-forge.onrender.com/sse`.
- Credenciales locales necesarias solo para las integraciones de Open Cloud y de Rustudio (`connect_open_cloud`, `connect_rustudio`).
- Latencia y throughput: no disponibles; dependen del tiempo de arranque de la instancia gratuita y de la red.
- Opciones de despliegue: cliente MCP compatible con Streamable HTTP o SSE; no aplican vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se dispone de datos sobre servidores MCP comparables en la informacion proporcionada.

| Aspecto | Rustudio Forge | Alternativas equivalentes |
|---|---|---|
| Tipo | Servidor MCP para UI y mapas de Roblox | no disponible |
| Numero de herramientas | 31 | no disponible |
| Licencia | no disponible | no disponible |
| Requisitos de pesos | ninguno (0.0 GB) | no disponible |
| Alojamiento | Instancia gratuita de Render con arranque en frio | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos, licencia ni metadatos de idioma; el uso comercial y la redistribucion quedan sin cobertura legal explicita.
- La descripcion de capacidades procede de la model card del autor; no hay evaluacion independiente ni benchmarks.
- El servicio corre en una instancia gratuita de Render que se suspende en inactividad; la primera peticion puede tardar aproximadamente un minuto, lo que penaliza usos interactivos y pipelines con timeouts cortos.
- La model card se corta en la seccion de limites honestos; la frase disponible indica que no hay simulacion de teclado y raton en Rustudio Web, por lo que la automatizacion de playtest no cubre entrada de teclado y raton.
- Los IDs de version son portables porque codifican el diseno, pero su longitud y consistencia tras cambios de esquema no se documentan.
- El critico y el autofix aplican reglas heuristicas; la propia model card reconoce limites de alcance en las comprobaciones por modo.
- El repositorio tiene 0 descargas y 1 like, sin senales de adopcion ni mantenimiento continuado; el README cita la version v0.2.0 sin changelog publicado.
- Las claves de Open Cloud y Rustudio se gestionan en sesion; `disconnect` las olvida, por lo que cualquier automatizacion debe verificar el estado de conexion con `forge_info`.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma porque el sistema no genera texto libre por si mismo; el comportamiento depende del agente de IA que invoque las herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/scbedre/rustudio-forge
- Endpoint MCP (Streamable HTTP): https://rustudio-forge.onrender.com/mcp
- Endpoint MCP heredado (SSE): https://rustudio-forge.onrender.com/sse
- Rustudio (aplicacion web): https://web.rustudio.org
- Repositorio fuente: https://huggingface.co/scbedre/rustudio-forge
