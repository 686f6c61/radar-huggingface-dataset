# qu4cklabs/godot-smash-profiles

## Resumen

`qu4cklabs/godot-smash-profiles` no es un modelo de inteligencia artificial, sino un repositorio de perfiles de compilación y parches para el motor de videojuegos Godot 4.8-stable. Lo publica QuackLabs (qu4cklabs) bajo licencia MIT y su propósito es generar binarios de Godot recortados (*stripped*) para juegos 3D con Vulkan Mobile orientados a portátiles con GPU integrada (clase Ryzen 4700U) y Steam Deck.

El repositorio incluye un perfil de SCons (`custom.py`), scripts de compilación reproducible para `linuxbsd` y `windows-mingw`, utilidades de verificación de flags y un parche C++ que amplía el buffer de variables globales de shader de 65 536 a 262 144. La propuesta elimina más de 30 módulos no usados (física 2D, XR/VR, redes, navegación, decodificadores de vídeo, C#/Mono, etc.) y mantiene únicamente el runtime 3D necesario: Vulkan Mobile, Jolt Physics, decodificación de texturas BasisU/BCdec, oclusión, audio y fuentes.

Es relevante para desarrolladores de videojuegos que necesitan reducir el tamaño del binario y ajustar el rendimiento en hardware modesto sin renunciar a la reproducibilidad de la build. El autor reporta, en su propio proyecto y hardware, una reducción de 87 MB de texturas embebidas no usadas y un rango de 35 a 56 FPS en gráficos integrados, cifras que no constituyen benchmarks universales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (perfil de compilación SCons para el motor Godot 4.8-stable, commit `6b1d9928daae3867beddb1110a99468b4b09cf34`) |
| Parametros totales | No aplica (no es un modelo de IA) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | No aplica (archivos de configuración y scripts: `custom.py`, `build_godot_smash.sh`, `verify_flags.sh`, `probe.sh`, parche `.patch`, `override.cfg.example`) |

## Arquitectura y entrenamiento

No es un modelo entrenado. El componente técnico central es un perfil de SCons para Godot 4.8-stable en configuración `template_release` para `x86_64`, con `optimize="speed"`, `lto="full"`, `debug_symbols=False`, `use_static_cpp=True`, `production=True`, `deprecated=False`, `tests=False`, `disable_exceptions=True` y `disable_overrides=False`.

El perfil resuelve varios problemas de compilación cruzada: usa `-mtune=znver2 -O3 -fno-math-errno -fomit-frame-pointer` en lugar de `-march=znver2` para evitar incompatibilidades de multi-ISA AVX2/LTO con Embree; separa flags ELF y Windows mediante la variable `SMASH_TARGET` (`linuxbsd` añade `-fno-plt` y `-fno-semantic-interposition`; `windows-mingw` omite los flags exclusivos de ELF; `windows-msvc` usa `/arch:AVX2 /Oi /fp:fast`); y desactiva Wayland (`wayland=False`) para eliminar la dependencia de `wayland-scanner`, ya que gamescope funciona vía XWayland.

La lista de módulos permitidos incluye `jolt_physics`, `raycast`, `meshoptimizer`, `glslang`, `bcdec`, `basis_universal`, `gdscript`, `gltf`, `ogg`/`vorbis`/`mp3`, `webp`/`jpg`/`svg`, `freetype`/`msdfgen`/`text_server_fb`, `zip` y `noise`. Se eliminan `godot_physics_3d`, `godot_physics_2d`, XR/VR, networking/WebRTC/WebSocket/ENet, `navigation_2d/3d`, `theora`, `camera`, `upnp`, `xatlas_unwrap`, `vhacd`, `gridmap`, `csg`, `cvtt`, `betsy`, `lightmapper_rd`, `text_server_adv`, `mono`, `fbx`, `astcenc`, `ktx`, `mbedtls`, `jsonrpc`, `objectdb_profiler`, `interactive_music`, `visual_shader` y `tilemap`. El parche `0001-global-shader-var-buffer-262144.patch` modifica `servers/rendering/rendering_server.cpp` para elevar `rendering/limits/global_shader_variables/buffer_size` de 65 536 a 262 144.

## Capacidades

- Generación de plantillas de exportación `template_release` de Godot 4.8-stable recortadas para juegos 3D con Vulkan Mobile.
- Compilación reproducible con verificación de hash de commit y puertas de idempotencia (`git apply --check` directo e inverso).
- Verificación automática de todos los flags `disable_*`, `module_*` y de compilador/enlazador contra `scons --help` mediante `verify_flags.sh`.
- Comprobación de dependencias del host de compilación (`scons`, `mingw`, `pkg-config`, `python3-venv`, `git`) mediante `probe.sh`.
- Compilación cruzada para `linuxbsd` y `windows-mingw`, con opción `SKIP_WINDOWS=1` para omitir la compilación cruzada con MinGW.
- Aplicación de un parche C++ para ampliar el buffer global de variables de shader.
- Preset de runtime Vulkan Mobile de ejemplo (`override.cfg.example`) con `directional_shadow/size=1024` y `positional_shadow/atlas_size=512`.
- No incluye capacidades de IA: no hay generación de texto, razonamiento, tool calling, visión ni multilingüismo.

## Casos de uso

- Juegos 3D con Vulkan Mobile en portátiles con GPU integrada: el perfil elimina módulos no usados y ajusta flags a Zen 2, lo que reduce el tamaño del binario y el consumo de recursos en equipos como la clase Ryzen 4700U.
- Distribución para Steam Deck: la combinación de `wayland=False`, flags ELF optimizados y módulos recortados simplifica la build para gamescope sobre XWayland.
- Reducción del tamaño de paquetes de juego: el autor reporta que, combinado con un eliminador de texturas GLB, se retiraron 87 MB de texturas embebidas no usadas en una pasada y unos 8 MB adicionales en una segunda pasada.
- Pipelines de integración continua reproducibles: `build_godot_smash.sh` verifica el hash de commit y comprueba idempotencia del parche, lo que permite builds deterministas en CI.
- Validación previa de flags de SCons: `verify_flags.sh` comprueba contra `scons --help` que no haya flags inválidos antes de lanzar una compilación larga.
- Ajuste de sombras en tiempo de ejecución: `override.cfg.example` sirve como plantilla para bajar el tamaño de sombras direccionales y el atlas de sombras posicionales en hardware limitado.
- Proyectos que necesitan más variables globales de shader: el parche eleva el límite de 65 536 a 262 144 sin depender de la configuración del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona cifras de su propio proyecto y hardware (87 MB de texturas eliminadas y entre 35 y 56 FPS en gráficos integrados), pero explícitamente no las presenta como benchmarks universales.

## Requisitos de hardware

- No aplica VRAM de inferencia: no es un modelo de IA. Los requisitos son los de compilar Godot 4.8-stable desde código fuente.
- Host de compilación: se requieren `scons`, `mingw` (para la compilación cruzada a Windows), `pkg-config`, `python3-venv` y `git`, según `probe.sh`.
- El tiempo de compilación depende del número de núcleos; los scripts aceptan `JOBS=$(nproc)`.
- Hardware objetivo de los binarios generados: portátiles con GPU integrada (clase Ryzen 4700U) y Steam Deck; el autor reporta 35-56 FPS en su proyecto con gráficos integrados.
- Despliegue: los binarios resultantes son plantillas de exportación de Godot para `linuxbsd` y `windows-mingw`; no hay opciones de servidor de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no aplica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible en el sentido de modelos de IA. Como referencia dentro de la misma categoría (perfiles de compilación de Godot), las alternativas serían las plantillas de exportación oficiales de Godot 4.8-stable, que incluyen todos los módulos por defecto y no aplican los recortes ni el parche de shader buffer de este repositorio.

| Alternativa | Módulos | Parche shader buffer | Licencia | Disponibilidad |
|---|---|---|---|---|
| `qu4cklabs/godot-smash-profiles` | Lista de permitidos (~30+ módulos eliminados) | Sí (65 536 → 262 144) | MIT | Hugging Face y GitHub |
| Plantillas oficiales de Godot 4.8-stable | Todos por defecto | No | MIT | Sitio oficial de Godot |

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como tal ni usarse para tareas de generación, razonamiento o visión.
- Las cifras de rendimiento (35-56 FPS, 87 MB eliminados) provienen de un proyecto y hardware concretos del autor y no son garantía para otros proyectos.
- El perfil está fijado al commit `6b1d9928daae3867beddb1110a99468b4b09cf34` de Godot 4.8-stable; cambios posteriores en Godot pueden invalidar el parche o los flags.
- El parche de `global_shader_variables/buffer_size` modifica código C++ de Godot; el propio autor recomienda, si se prefieren binarios oficiales, sobrescribir esa clave en `project.godot` en lugar de parchear.
- Al eliminar módulos como `mono`, `fbx`, `navigation_2d/3d`, `visual_shader`, `tilemap` o networking, los proyectos que dependan de esas funcionalidades no funcionarán con estos binarios.
- `wayland=False` implica que la build no soporta Wayland nativo; gamescope funciona vía XWayland.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de mantenimiento continuado más allá de la fecha de actualización registrada.
- La licencia MIT permite uso comercial, pero el usuario asume la responsabilidad de verificar la compatibilidad con su versión de Godot y su proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/qu4cklabs/godot-smash-profiles
- Repositorio GitHub: https://github.com/qu4cklabs/godot-smash
- Sitio del autor: https://quacklabs.dev
- Contacto: mailto:contact@quacklabs.dev
