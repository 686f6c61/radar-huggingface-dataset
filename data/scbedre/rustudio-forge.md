# scbedre/rustudio-forge

## Resumen
Rustudio Forge (identificador `scbedre/rustudio-forge`) no es un modelo de lenguaje, sino un repositorio de Hugging Face que hospeda el codigo y la documentacion de un servidor MCP (Model Context Protocol) desplegado en `https://rustudio-forge.onrender.com/mcp`. El servidor actua como intermediario entre un asistente de IA (ChatGPT, Claude, Cursor, Codex u otro cliente MCP) y Rustudio (web.rustudio.org), un entorno web de edicion para Roblox, de modo que la IA pueda disenar interfaces HUD y mapas, previsualizarlos, validarlos y aplicarlos sobre un proyecto real.

La propuesta tecnica es un conjunto de herramientas expuestas por MCP: `design_hud`, `preview_hud`, `lint_hud`, `get_luau` y `apply_hud` para interfaces; `design_map`, `preview_map`, `validate_map`, `get_luau` y `apply_map` para mapas; `generate_ui_art` para arte de interfaz en PNG con 9-slice; y un bloque de herramientas de subida de activos a traves de Roblox Open Cloud Assets API (`connect_open_cloud`, `upload_asset`, `upload_status`).

Es relevante porque traslada la generacion de contenido Luau y mapas voxel desde un LLM generico a un servidor con conocimiento especifico del dominio (temas curados, componentes prefabricados, materiales y paletas reales de Roblox, presets de iluminacion, criticas automaticas de solapes y saltos imposibles) y porque la comprobacion previa antepone una capa de validacion determinista al resultado del modelo. No hay pesos, arquitectura ni datos de entrenamiento asociados al repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene un servidor MCP, no un modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el tamano del repositorio es de 0.0 GB) |

Datos adicionales del repositorio: autor `scbedre`, creado el 2026-12-28, sin descargas ni likes en el momento de la consulta, etiqueta de region `us`, sin pipeline declarado.

## Arquitectura y entrenamiento
No existe arquitectura de red neuronal asociada. El componente tecnico es un servidor MCP con transporte Streamable HTTP en `/mcp` y transporte SSE heredado en `/sse`, publicado en una instancia gratuita de Render que se suspende por inactividad y puede tardar aproximadamente un minuto en responder tras el arranque en frio.

La capa de dominio incluye generacion de Luau para `ScreenGui` con `UIAspectRatioConstraint`, `UISizeConstraint`, `UIListLayout`, `UIGridLayout`, `UIPadding`, `IgnoreGuiInset` con `ScreenInsets.DeviceSafeInsets`, `UICorner`, `UIStroke`, `UIGradient`, sombras suaves por capas y familias de fuentes mediante `Font.new`, acompanadas de un LocalScript `ForgeHudFX` con tweens de hover y press, apertura y cierre de paneles, animacion de barras, salud enlazada a `Humanoid`, teclas numericas de hotbar y notificaciones. En mapas emplea kits tematicos (forest con biomas forest, meadow, desert, snow, island y volcanic; city; obby; arena; sci-fi), terreno voxel mediante `WriteVoxels` con `FillBlock` como alternativa, dispersion de props por poisson-disc, presets de iluminacion (day, sunset, night, neon, foggy con `Future`, `Atmosphere`, `Bloom`, `ColorCorrection`, `SunRays` y `Clouds`) y scripts de checkpoint y kill-brick en secciones obby con saltos dimensionados contra la fisica R15 por defecto.

El bucle de calidad combina previsualizacion y critica: vistas previas HUD para movil 19.5:9, PC 16:9 y tableta con reglas de maquetacion de Roblox, lint de solapes, elementos fuera de pantalla, areas inseguras, texto demasiado pequeno en movil, objetivos tactiles, contraste, saturacion visual y colisiones con la interfaz central; en mapas, render isometrico y plano cenital anotado, con deteccion de piezas flotantes, z-fighting, costuras, piezas enterradas, saltos inalcanzables o demasiado exigentes, cruces de ruta, aterrizajes diminutos, ausencia de spawn y presupuestos de piezas y luces. La conexion con la ventana de Rustudio se realiza mediante URL y token almacenados solo en memoria del servidor hasta 12 horas, con registro de peticiones desactivado.

## Capacidades
- Generacion de interfaces HUD en Luau a partir de descripciones en lenguaje natural o JSON.
- Catalogo curado de cinco temas: `modern_dark`, `cartoony_sim`, `scifi_neon`, `fantasy_rpg` y `fnf_rhythm`.
- Componentes prefabricados: barras de salud, stamina, mana y experiencia, hotbar, monedas, gemas, minimapa, botones laterales, notificaciones toast, temporizador de ronda, boton CTA, panel de tienda, panel de ajustes, barra de salud y linea de puntuacion de FNF, receptores de flechas, combo y rating.
- Generacion de arte de interfaz en PNG (`generate_ui_art`): paneles, botones, pills, slots, pista y relleno de barra con 9-slice y `SliceCenter`, ademas de iconos (moneda, gema, corazon, rayo, estrella, engranaje, bolsa, cofre, espada, pin, cerrar, mas y flechas).
- Construccion de mapas con terreno voxel, agua, caminos, materiales reales, paletas, maquetacion en rejilla y dispersion de props.
- Previsualizacion y lint automatico de disenos HUD y validacion fisica y geometrica de mapas.
- Subida de activos a Roblox mediante Open Cloud Assets API con devolucion de `rbxassetid://` y escritura directa del identificador en una propiedad de Rustudio.
- Control de pruebas en vivo a traves del MCP de la ventana de Rustudio: `connect_rustudio`, `playtest`, `screenshot`, `read_output`, `inspect_live_hud`, `check_map_live` y `rustudio_call` (incluye `run_luau` en cliente).
- Introspeccion de estado con `forge_info` y revocacion de credenciales con `disconnect`.
- Soporte de clientes MCP: ChatGPT con conectores personalizados, Claude web y escritorio, Codex y otros clientes MCP via `config.toml`, Cursor y VS Code mediante `mcp.json` (sondeo web de Herramientas en lugar de function calling en sentido generico).
- No dispone de capacidades de vision, audio ni razonamiento multi-turno propias: esas funciones las aporta el cliente MCP con el que se conecta.

## Casos de uso
- Prototipado de HUD para un juego de Roblox: la IA describe un HUD en lenguaje natural, obtiene el Luau generado con `design_hud`, revisa el aviso de lint, ajusta y aplica con `apply_hud`; el servidor ya valida solapes y areas seguras antes de publicar en el proyecto.
- Produccion de interfaces coherentes entre equipos: el uso de los cinco temas curados y de componentes prefabricados permite que varios disenadores generen HUD homogeneos sin reinventar estilos poda vez.
- Auditoria de calidad de interfaz existente: `inspect_live_hud` y `lint_hud` senalan texto demasiado pequeno en movil, objetivos tactiles pequenos, contraste insuficiente y colisiones con la interfaz central de Roblox.
- Construccion de mapas obby jugables: el generador dimensiona los saltos contra la fisica R15 y el validador detecta saltos imposibles, aterrizajes diminutos y cruces de ruta, de modo que el mapa resulta completable sin ajustes manuales previos.
- Iteracion con prueba real: `connect_rustudio` junto con `playtest`, `screenshot` y `read_output` permite al asistente ejecutar el juego, capturar la vista 3D y leer la salida de consola para corregir errores Luau en la misma sesion.
- Subida automatizada de recursos: `upload_asset` envia el PNG generado a Open Cloud y escribe el `rbxassetid://` resultante en la propiedad correspondiente, evitando la subida manual de arte de interfaz.
- Diseno de escenarios de iluminacion: los presets day, sunset, night, neon y foggy con `Future`, `Atmosphere`, `Bloom` y `ColorCorrection` permiten generar variantes de un mismo mapa para comparar el resultado sin escribir iluminacion a mano.
- Incrustacion en flujos de agentes genericos: cualquier cliente MCP con soporte de Streamable HTTP puede anadir el servidor con una URL sin autenticacion propia, lo que simplifica demos y pruebas internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No aplica GPU: el componente es un servidor MCP remoto alojado por el autor en una instancia gratuita de Render; no hay inferencia local ni pesos que cargar.
- El cliente necesita un navegador con la pestana de Rustudio abierta en `web.rustudio.org` para las funciones que empujan cambios o leen el estado del juego; una pestana en segundo plano o cerrada devuelve 401.
- Latencia: la primera peticion tras un periodo de inactividad puede tardar aproximadamente un minuto por el arranque en frio de la instancia gratuita; el resto del tiempo depende de la red y de Rustudio.
- Throughput: no disponible.
- Despliegue: no hay opciones de despliegue local documentadas en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). La integracion con clientes MCP se realiza colgando de `https://rustudio-forge.onrender.com/mcp` o, para clientes antiguos solo SSE, de `https://rustudio-forge.onrender.com/sse`.
- La configuracion de credenciales de Rustudio puede pasarse por URL (`rustudio_url` y `rustudio_token`) o por las cabeceras `X-Rustudio-Url` y `X-Rustudio-Token`.

## Comparativa con modelos similares
No disponible: no se han proporcionado datos de rendimiento ni referencia a otros servidores MCP comparables. La siguiente tabla recoge unicamente los atributos factibles de contraste frente a modelos de lenguaje abiertos, dado que la categoria del artefacto es distinta.

| Criterio | Rustudio Forge | Modelo LLM abierto de 7-14 B (referencia generica) |
|---|---|---|
| Tipo de artefacto | Servidor MCP con herramientas para Roblox | Modelo de lenguaje con pesos |
| Parametros | no aplica | 7-14 B tipicamente (no verificado en esta ficha) |
| Contexto | no disponible | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | Servidor publico en Render, sin autenticacion propia | Segun el repositorio correspondiente |
| Funcion principal | Generar, validar y aplicar Luau, HUD y mapas a traves de Rustudio | Generar texto, codigo y razonamiento general |

## Limitaciones y advertencias
- No hay simulacion de teclado y raton en Rustudio Web ni en iPhone: el cliente oculta `send_input`; las interacciones deben probarse con `rustudio_call("run_luau", ...)` con objetivo de cliente.
- Las subidas de activos van por Open Cloud, no por Rustudio, porque la herramienta `upload_asset` de Rustudio tambien esta oculta en la version web.
- `inspect_live_hud` depende de que Rustudio calcule la maquetacion de las GUI (AbsolutePosition y TextBounds) en el DataModel de edicion o de cliente.
- Cuando no puede obtener una captura en vivo, `screenshot` devuelve un render propio del diseno y lo advierte; esa imagen no refleja el juego en ejecucion.
- Las previsualizaciones usan fuentes de aspecto parecido gratuitas (Montserrat por Gotham y Nunito Sans por Builder Sans); el juego emplea las fuentes reales de Roblox, por lo que puede haber diferencias metricas.
- Los identificadores de diseno (`hud_...`, `map_...`, `art_...`) residen en memoria del servidor y se pierden al reiniciar la instancia gratuita; es necesario volver a ejecutar la herramienta de diseno si aparece "Unknown id".
- La pestana de Rustudio debe permanecer abierta y activa: una pestana en segundo plano o cerrada responde con 401.
- La URL y el token de Rustudio solo se conservan en memoria hasta 12 horas o hasta invocar `disconnect`; se recomienda llamar a `disconnect` al terminar para no dejar la sesion abierta.
- La instancia gratuita duerme por inactividad y puede tardar cerca de un minuto en despertar.
- La licencia no esta declarada: no puede asumirse uso comercial sin consultar al autor.
- No hay declaracion de sesgos ni de riesgo de alucinacion por tratarse de un servicio de herramientas; los errores posibles se centran en Luau generado que no compila o que no cumple restricciones, parcialmente mitigado por el lint y la validacion, pero no garantizado.
- El servidor expone una URL publica sin autenticacion propia; el control de acceso efectivo depende del token de Rustudio y de las credenciales de Open Cloud.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/scbedre/rustudio-forge
- Servidor MCP (Streamable HTTP): https://rustudio-forge.onrender.com/mcp
- Servidor MCP (SSE heredado): https://rustudio-forge.onrender.com/sse
- Rustudio (entorno web de edicion): https://web.rustudio.org
- Documentacion adicional, paper o blog: no disponible.
